import requests
from requests.auth import HTTPBasicAuth
from datetime import datetime
import time
import pandas as pd
from tqdm.notebook import tqdm


class JiraClient:
    def __init__(self, jira_url: str, username: str, api_token: str):
        self.jira_url = jira_url
        self.username = username
        self.api_token = api_token

    def call_jira_api(self, jira_api_endpoint: str, jql: str, start_at: int = 0, max_results: int = 50,
                      retries: int = 3):
        # 成员属性jira_url，拼传的参jira_api_endpoint
        url = f"{self.jira_url}{jira_api_endpoint}"
        params = {
            'jql': jql,
            'startAt': start_at,
            'maxResults': max_results,
            'expand': 'changelog'
        }

        headers = {'Content-Type': 'application/json'}

        # Retry logic
        # 重试逻辑，重试次数retries默认3
        for attempt in range(retries):
            # 响应 = 发送 HTTP GET 请求
            # HTTPBasicAuth 通常是用来处理 HTTP 基本认证（Basic Authentication）的一种方式
            response = requests.get(
                url,
                params=params,
                auth=HTTPBasicAuth(self.username, self.api_token),
                headers=headers
            )
            # 状态码200成功
            if response.status_code == 200:
                # 直接返回响应
                return response
            else:
                # 否则输出错误信息：Attempt（尝试），错误原因
                print(f"Attempt {attempt + 1} failed: {response.status_code}, {response.text}")
                time.sleep(2 ** attempt)  # Exponential backoff
        # 重试次数用完没成功返回错误信息手动抛出异常
        raise Exception(f"Failed to fetch data from Jira after {retries} retries.")

    def get_all_issues(self, jira_api_endpoint: str, jql: str):
        start_at = 0
        max_results = 50
        all_issues = []

        # Fetch all issues
        while True:
            print(f"Fetching issues from {start_at} to {start_at + max_results - 1}.")

            response = self.call_jira_api(jira_api_endpoint, jql, start_at=start_at, max_results=max_results)
            # 运行到这返回没问题，
            # 将 HTTP 响应的内容解析为 JSON 格式，并返回一个 Python 字典或列表。通常，HTTP 响应的内容是 JSON 格式的字符串，response.json() 会将其转换为 Python 对象。
            # 安全地获取字典中的值 'issues' []是默认值，如果键 'issues' 不存在于字典中，则返回一个空列表 []
            issues = response.json().get('issues', [])
            # 获取到的issues添加到all_issues
            all_issues.extend(issues)

            total = response.json().get('total', 0)
            print(total)
            start_at += max_results
            #
            print(start_at)
            if start_at >= total:
                break

        return all_issues
    # 转换响应
    def transform_response(self, issues):
        status_changes = []

        print("Transforming response...")
        # Transform the response
        for issue in issues:

            issue_id = issue["id"]
            status = []

            first_created_date = issue['fields']['created']
            # 在返回的issue中获取changelog变更日志没有返回默认空字典
            changelog = issue.get('changelog', {})
            # 从变更日志中获取历史
            histories = changelog.get('histories', [])

            # print('histories',histories)
            # print('changelog',changelog)
            loop_id = 0

            for history in histories:

                history_id = history['id']
                items = history.get('items', [])

                for item in items:

                    # print(item)
                    # 在历史记录中找到字段 状态
                    if item['field'] == 'status':
                        status.append({
                            "issue_id": issue_id,
                            'key': issue["key"],
                            'history_id': history_id,
                            'from': item.get('fromString'),
                            'to': item.get('toString'),
                            'start': first_created_date,
                            'end': history['created']
                        })
                        loop_id += 1

            if loop_id == 0:
                print(issue["key"], "No 'status' field found in any history.")
                status.append({
                    "issue_id": issue_id,
                    'key': issue["key"],
                    'history_id': '0',
                    'from': 'To Do',
                    'to': None,
                    'start': first_created_date,
                    'end': None
                })
            #  history_id 键的值对列表进行排序
            sorted_status = sorted(status, key=lambda x: x['history_id'])

            for i in range(len(sorted_status) - 1):
                sorted_status[i + 1]['start'] = sorted_status[i]['end']

            status_changes += sorted_status
        # 结果应该是将issues中提取的变为一个列表存着一个个字典{
        #                             "issue_id": issue_id,
        #                             'key': issue["key"],
        #                             'history_id': history_id,
        #                             'from': item.get('fromString'),
        #                             'to': item.get('toString'),
        #                             'start': first_created_date,
        #                             'end': history['created']
        #                         }
        return status_changes


class JiraDataProcessor:
    closed_status = [
        "Closed", "Passed", "Ready for BSC Test", "PROD Released", "Ready for Release",
        "CAB-Closed", "Ready for Testing", "Ready for Test", "Ready for JP Test",
        "READY FOR JP TEST", "Closed incomplete", "Done", "Cancel", "AfterGolive",
        "CAB-To-Be-Reviewed", "CAB-Conditionally Approved", "Before Biz Go-live",
        "CAB-Approved", "CAB-Rejected", "CAB-Released", "Closed Incomplete",
        "Completed", "Done.", "Resolved"
    ]

    def __init__(self, data):
        self.df = pd.DataFrame(data)
        # self.df['current'] = None

    def process_data(self):
        # 调用方法
        # 添加一个每个组最后记录
        self._sort_and_expand_data()
        # 添加/修改列sequence值为issue_id分组后组内位置
        self._generate_sequence()
        # 将时间转换
        self._convert_datetime()
        # self.df['week_id'] = year * 100 + week
        self._generate_week_id()
        # self.df['end_week'] = year * 100 + week
        self._generate_end_week()
        # current_status分组后from列每组最后一行数据，created_week分组后每组第一行数据
        self._determine_current_and_created_week()
        #将第一个状态置空
        self._determine_previous_status()
        # Category判断类别新的结束的
        self._apply_categorization()
        # 修改columns名
        self._rename()
        self._generate_close_in_transit()

        return self.df[
            ['week_id', 'issue_id', 'history_id', 'jira_key', 'from_status', 'to_status', 'start_dt', 'end_dt',
             'sequence', 'bug_status', 'end_week', 'max_bug_status', 'close_in_transit', 'cumcount', 'is_last']]

    def _sort_and_expand_data(self):
        # 先过滤一下将history_id不为0的过滤出来
        res_df = self.df[self.df['history_id'] != '0']
        # 根据issue_id和history_id排序，直接在原DataFrame上进行修改
        res_df.sort_values(by=['issue_id', 'history_id'], inplace=True)

        # 按照issue_id分组，获取每个分组的最后一条记录，创建一个新df
        last_rows = res_df.groupby('issue_id').tail(1).copy()
        last_rows['from'] = last_rows['to'].copy()
        last_rows['start'] = last_rows['end'].copy()
        last_rows['to'] = None
        last_rows['end'] = None
        # 链接两个df返回新df
        result_df = pd.concat([self.df, last_rows])
        # 成员df = 新df并重置索引，丢弃原来的索引
        self.df = result_df.reset_index(drop=True)

    def _generate_sequence(self):
        self.df['sequence'] = self.df.groupby('issue_id').cumcount() + 1

    def _convert_datetime(self):
        #                      转换格式 datetime            遇到无法转换转换为 NaT（Not a Time）   转换时区
        self.df['start'] = pd.to_datetime(self.df['start'], utc=True, errors='coerce').dt.tz_convert('Asia/Singapore')
        self.df['end'] = pd.to_datetime(self.df['end'], utc=True, errors='coerce').dt.tz_convert('Asia/Singapore')

    def _generate_week_id(self):
        #                                    创建一个表示 3 天的时间间隔
        adjusted_date = self.df['start'] - pd.Timedelta(days=3)
        # adjusted_date = self.df['start']
        year = adjusted_date.dt.year
        week = adjusted_date.dt.isocalendar().week
        self.df['week_id'] = year * 100 + week

    def _determine_current_and_created_week(self):
        self.df['current_status'] = self.df.groupby(['issue_id', 'week_id'])['from'].transform('last')
        self.df['created_week'] = self.df.groupby('issue_id')['week_id'].transform('first')

    def _determine_previous_status(self):
        # self.df['previous_status'] = self.df.groupby('issue_id')['current_status'].shift(1)
        # 每个分组的第一行的 current_status 值，然后将这些值向前移动一行
        df1 = self.df.groupby(['issue_id', 'week_id'])['current_status'].first().shift(1)
        self.df = pd.merge(self.df, df1, how='left', on=['issue_id', 'week_id'])

    def _apply_categorization(self):
        # 类别                  为每一行应用_categorize_tickets函数判断
        self.df['Category'] = self.df.apply(self._categorize_tickets, axis=1)

    def _rename(self):
        self.df = self.df.rename(
            columns={'key': 'jira_key', 'from': 'from_status', 'to': 'to_status', 'start': 'start_dt', 'end': 'end_dt',
                     'Category': 'bug_status'})

    def _categorize_tickets(self, row):
        created = row['created_week']
        current_status = row['from']

        before_status = row['current_status_y']
        reporting_week_start = row['week_id']
        # 如果创建且不为结束状态新的
        if created == reporting_week_start and current_status not in self.closed_status:
            return "New"

        if before_status in self.closed_status and current_status not in self.closed_status:
            return "Carry Forward"

        if current_status not in self.closed_status:
            return "Carry Forward"

        return "Closed"

    def _generate_end_week(self):
        # 删除包含缺失值的行或列
        adjusted_date = self.df['end'].dropna()
        adjusted_date = adjusted_date - pd.Timedelta(days=3)
        year = adjusted_date.dt.year
        week = adjusted_date.dt.isocalendar().week
        self.df['end_week'] = year * 100 + week

    def _compare_status(self, row):
        # pd.isna 是 Pandas 中的一个函数，用于检测缺失值。如果传入的值是 NaN，pd.isna 返回 True；否则返回 False。
        if pd.isna(row['bug_status_next']):
            return None
        if row['bug_status_last'] == 'Closed' and row['bug_status_next'] == 'Carry Forward':
            return 'y'

        elif row['bug_status_last'] == 'Closed' and row['bug_status_next'] == 'Closed':
            if row['bug_status_next_next'] == 'Carry Forward':
                return 'y'
            return 'n'
        else:
            return None

    def _generate_close_in_transit(self):
        # 根据'issue_id', 'week_id', 'sequence'排序，替换原df
        self.df.sort_values(by=['issue_id', 'week_id', 'sequence'], inplace=True)

        bug_status = self.df.groupby(['issue_id', 'week_id'])['bug_status'].last()

        bug_status_last = bug_status.reset_index(name='bug_status_last')
        bug_status_next = bug_status.shift(-1).reset_index(name='bug_status_next')
        bug_status_next_next = bug_status.shift(-2).reset_index(name='bug_status_next_next')

        self.df = self.df.merge(bug_status_last, on=['issue_id', 'week_id'], how='left')
        self.df = self.df.merge(bug_status_next, on=['issue_id', 'week_id'], how='left')
        self.df = self.df.merge(bug_status_next_next, on=['issue_id', 'week_id'], how='left')

        # self.df['bug_status_next'] = self.df['bug_status_next'].fillna(self.df['bug_status_last'])
        self.df['close_in_transit'] = self.df.apply(self._compare_status, axis=1)

        self.df['cumcount'] = self.df.groupby(['issue_id', 'week_id']).cumcount()
        self.df['is_last'] = self.df['cumcount'] == (
            self.df.groupby(['issue_id', 'week_id'])['cumcount'].transform('max'))
        self.df.loc[self.df['is_last'] == False, 'close_in_transit'] = None

        self.df = self.df.rename(columns={'bug_status_last': 'max_bug_status'})


if __name__ == '__main__':
    # 使用示例
    jira_url = 'https://bsc-oit.atlassian.net'
    jira_api_endpoint = '/rest/api/3/search'
    username = 'peixian.yeo@bsci.com'
    api_token = 'ATATT3xFfGF0f6FjiBAjoyD9U3sh7zxZK15XZoqF1qob3DJeFSlfnnmpVF8XXu1SCrzGfSibWS1iJJhM5bBbWeHZYCNXv-Uhq_hbZbIp63XZm4FKjvj43VEji1lryV4vaVDjZp8ijtn3TD9j6AAREt-_wx-MOoLvsPnZx0tYqaioY3P4lgaKMwE=6AF5DB71'

    jql = 'project=JIB and key=JIB-11224'

    jira_client = JiraClient(jira_url, username, api_token)

    issues = jira_client.get_all_issues(jira_api_endpoint, jql)
    # print(issues)

    data = jira_client.transform_response(issues)
    print('data:', data)

    processor = JiraDataProcessor(data)
    processed_df = processor.process_data()
    processed_df.to_csv('sites.csv')
    print(processed_df.head())

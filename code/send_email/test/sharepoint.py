import json
import os

import pandas as pd
from io import BytesIO
from office365.runtime.auth.authentication_context import AuthenticationContext
from office365.sharepoint.client_context import ClientContext


def process_pass(pass_list):
    if 'ALL' in pass_list:
        return 'ALL'
    else:
        return ', '.join(pass_list)

def sharepoint_conf(config_dir):

    with open(os.path.join(config_dir), "r", encoding="utf-8") as file:
        config = json.load(file)['sharepoint_server_connection']

    # extract all extract job related variable
    sharepoint_base_url = config['sharepoint_base_url']
    sharepoint_folder = config['sharepoint_folder']
    user = config["username"]
    password = config["password"]
    result = {
        'username': user,
        'password': password,
        'site_url': sharepoint_base_url,
        'folder_path': sharepoint_folder,
    }
    return result

def sharepoint_file_content(info):
    ctx = connection(info)
    file = ctx.web.get_file_by_server_relative_path(info['folder_path'])
    file_content = file.get_content().execute_query()
    bytes_file_obj = BytesIO(file_content.value)
    df = pd.read_excel(bytes_file_obj)
    print(df.head())
    result_df = df.groupby(['username', 'User email'])['Division'].apply(process_pass).reset_index()
    return result_df

def connection(conf_param):
    auth = AuthenticationContext(conf_param["site_url"])
    auth.acquire_token_for_user(conf_param["username"], conf_param["password"])
    ctx = ClientContext(conf_param["site_url"], auth)

    ### Step 2 Connect to Sharepoint & check files available in directory tree
    web = ctx.web
    ctx.load(web)
    ctx.execute_query()
    return ctx


data = sharepoint_conf("../airflow/dags/common/conf/secret.json")
perm_info = sharepoint_file_content(data)



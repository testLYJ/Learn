import requests

teams_webhook_url = "https://vadaxjp.webhook.office.com/webhookb2/6145969d-5671-4259-96b7-98213b69bf97@dba50de4-5123-47ef-93b9-3a5a2ffc9496/IncomingWebhook/b976c6f2f6344ed49f0e7ff878983e4c/304139ac-c13d-42f9-893e-35f23dc5ff9d/V27cyRYmff1h7luXHCT8JqdZJTWFaWGHlD-TXGEcl9-iM1"
message = {
    "text": "这是一条来自Python的自动消息！"
}

response = requests.post(teams_webhook_url, json=message)

print(response.text)
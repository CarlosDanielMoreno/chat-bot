import os
import time
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_URI = "https://" + "oauth2." + "googleapis.com" + "/token"
SCOPE_URL = "https://" + "www." + "googleapis.com" + "/auth/youtube.force-ssl"

def enviar_join(refresh_token, nombre_cuenta):
    creds = Credentials(
        token=None,
        refresh_token=refresh_token,
        token_uri=TOKEN_URI,
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        scopes=[SCOPE_URL]
    )

    youtube = build("youtube", "v3", credentials=creds)
    video_id = os.environ["YT_VIDEO_ID"]

    video_resp = youtube.videos().list(part="liveStreamingDetails", id=video_id).execute()
    live_chat_id = video_resp["items"][0]["liveStreamingDetails"]["activeLiveChatId"]

    youtube.liveChatMessages().insert(
        part="snippet",
        body={
            "snippet": {
                "liveChatId": live_chat_id,
                "type": "textMessageEvent",
                "textMessageDetails": {"messageText": "!join"}
            }
        }
    ).execute()

    print(f"Mensaje !join enviado correctamente con {nombre_cuenta}.")

enviar_join(os.environ["YT_REFRESH_TOKEN"], "Cuenta 1")
time.sleep(5)
enviar_join(os.environ["YT_REFRESH_TOKEN_2"], "Cuenta 2")
time.sleep(5)
enviar_join(os.environ["YT_REFRESH_TOKEN_3"], "Cuenta 3")

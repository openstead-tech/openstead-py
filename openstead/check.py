import os

from supabase import create_client

client = create_client(os.environ["OPENSTEAD_URL"], os.environ["OPENSTEAD_PUBLISHABLE_KEY"])
rows = client.table("openstead_connect_sdk_probe").select("id,marker").limit(2).execute().data
assert rows == [{"id": 27, "marker": "studio-sdk-isolated"}], rows
print("Python SDK read the expected Openstead Studio fixture")

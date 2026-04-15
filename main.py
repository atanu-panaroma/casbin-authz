import asyncio
import os

import casbin
from casbin_pymongo_adapter.asynchronous import Adapter
from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.environ["MONGO_URI"]
db_name = os.environ["DB_NAME"]
collection_name = os.environ["COLLECTION_NAME"]


async def main():
    # Any async mongo client can be reused to use the adapter
    adapter = Adapter(uri=mongo_uri, db_name=db_name, collection=collection_name)
    print("Mongo Adapter Init")

    enforcer = casbin.AsyncEnforcer("./model.conf", adapter, enable_log=True)
    await enforcer.load_policy()

    await enforcer.add_policy("admin", "/add-org", "POST", "deny")
    await enforcer.add_policy("admin", "/add-user", "POST", "allow")

    # Mock request params
    sub = "admin"
    obj = "/add-user"
    act = "POST"

    enforcer.enforce(sub, obj, act)


if __name__ == "__main__":
    asyncio.run(main())

import json

from .asset_path import ASSET_PATH

with open(ASSET_PATH + "conf.json") as j:  # noqa: PTH123
    conf = json.loads(j.read())

with open(ASSET_PATH + "conf/patterns.json") as j:  # noqa: PTH123
    patterns_data = json.loads(j.read())

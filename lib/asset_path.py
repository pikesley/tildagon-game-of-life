# https://tildagon.badge.emfcamp.org/tildagon-apps/reference/ctx/#adding-images
import os

try:
    apps = os.listdir("/apps")
    path = ""
    ASSET_PATH = "apps/"

    if "github_user_tildagon_game_of_life" in apps:
        ASSET_PATH = "/apps/github_user_tildagon_game_of_life/"

    if "game_of_life" in apps:
        ASSET_PATH = "apps/game_of_life/"

except FileNotFoundError:
    ASSET_PATH = ""

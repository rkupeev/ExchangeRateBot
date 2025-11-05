

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import DirectoryPath, SecretStr

#from pathlib import Path
#ROOD_DIR: DirectoryPath = Path(__file__).parent.parent

class BotSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=f'/.env', 
                                      env_file_encoding='utf-8')
    BOT_TOKEN: SecretStr


class Settings():
    bot: BotSettings = BotSettings()

settings = Settings()
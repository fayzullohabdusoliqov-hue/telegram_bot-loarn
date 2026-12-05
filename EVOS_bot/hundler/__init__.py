from aiogram import Router
from . import start, about, btns_commands

def message_routers():
     router = Router()
     router.include_router(start.router)
     router.include_router(about.router)
     router.include_router(btns_commands.router)

     return router
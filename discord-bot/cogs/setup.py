import constants as const
import discord
import logging
import utils

from discord import app_commands
from discord.ext import commands


log = logging.getLogger('discord')
_users = 'static/data/users.json'


class RegistrationMod(commands.Cog):
    def __init__(self, bot):
        log.info(f'{__name__} initializing')
        self.bot = bot


    @app_commands.command(description='Clears division and driver roles.')
    @app_commands.checks.has_any_role(*const.ADMIN_ROLES)
    async def wipe_roles(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(ephemeral=True)
        guild = interaction.guild

        for role_id in const.ROLES_TO_WIPE:
            role = guild.get_role(role_id)

            for member in list(role.members):
                try:
                    await member.remove_roles(role)
                except discord.Forbidden:
                    message = f'Jessica was not able to remove {role.name} from {member.display_name}'
                    log.warning(message)
                    await interaction.followup.send(message, ephemeral=True)
                except discord.HTTPException:
                    continue

        await interaction.follup.send("Role clearing completed. This did not affect drivers role.", ephemeral=True)
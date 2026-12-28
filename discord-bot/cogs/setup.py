import constants as const
import discord
import logging

from discord import app_commands
from discord.ext import commands


log = logging.getLogger('discord')


class SeasonSetup(commands.Cog):
    def __init__(self, bot):
        log.info(f'{__name__} initializing')
        self.bot = bot


    @app_commands.command(description='Clears division and driver roles.')
    @app_commands.checks.has_any_role(*const.ADMIN_ROLES)
    @app_commands.guild_only()
    async def wipe_roles(self, interaction: discord.Interaction) -> None:
        await interaction.response.defer(ephemeral=True)
        await self.clear_wipeable_roles(interaction)
        await self.move_drivers(interaction)
        await interaction.followup.send('Role clearing completed.', ephemeral=True)

    async def clear_wipeable_roles(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        log.info(f'Roles to wipe: {const.ROLES_TO_WIPE}')

        for role_id in const.ROLES_TO_WIPE:
            role = discord.utils.get(guild.roles, id=int(role_id))

            for member in list(role.members):
                try:
                    await member.remove_roles(role)
                except discord.Forbidden:
                    message = f'Jessica was not able to remove {role.name} from {member.display_name}'
                    log.warning(message)
                    await interaction.followup.send(message, ephemeral=True)
                except discord.HTTPException:
                    continue


    async def move_drivers(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        driver_role = discord.utils.get(guild.roles, name='drivers')
        return_role = discord.utils.get(guild.roles, id=int(const.RETURN_DRIVER_ROLE))

        for member in list(driver_role.members):
            try:
                await member.remove_roles(driver_role)
                await member.add_roles(return_role)
            except discord.Forbidden:
                message = (f'Jessica was not able to remove {driver_role} or add {return_role} for '
                           f'{member.display_name}')
                log.warning(message)
                await interaction.followup.send(message, ephemeral=True)
            except discord.HTTPException:
                continue


async def setup(bot):
    await bot.add_cog(SeasonSetup(bot))

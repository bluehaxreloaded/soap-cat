import discord
from discord.ext import commands

SOAPER_ROLES = [1345177409154191414, 1316931678509334548]  # Soaper in Bluehax, Reloaded, void in Voids


async def is_soaper(ctx: discord.ApplicationContext) -> bool:
    """Whether whoever ran a command is a Soaper or higher. Raises MissingRole if they aren't."""
    for id in SOAPER_ROLES:
        try:
            if ctx.user.roles[-1] >= ctx.guild.get_role(id):
                return True
        except TypeError:
            pass  # the role isn't in this server
        else:
            raise commands.MissingRole(id)
    return False


def can_run():
    return commands.check(is_soaper)

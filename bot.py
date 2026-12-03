# =====================================================================
# ROCKY'S MILITARY — USMC (U.S. MARINE CORPS) SERVER AUTO-BUILDER BOT
# 1-Command Setup: Creates ALL 40+ authentic USMC Roles, Dashed Dividers,
# Unit Roles (MARSOC, Force Recon, Aviation, MCRD) & 8 Locked Categories!
# Auto-posts Chain of Command + Rocky's Military Links Hub!
# Commands: /build_usmc, /build_usmc_roles, /build_usmc_channels
# Requirements: discord.py, aiohttp | Env Var: BOT_TOKEN
# =====================================================================
import asyncio
import os
import time
import aiohttp
from aiohttp import web
import discord
from discord.ext import commands

TOKEN = os.getenv("BOT_TOKEN", "").strip().strip('"').strip("'")
START_TIME, BOT_STATUS = time.time(), "Starting..."

# Official Rocky's Military Core Links (auto-posted in Important Links)
ROBLOX_GROUP_URL = "https://www.roblox.com/groups/35341277"
RULES_DOC_URL = "https://docs.google.com/document/d/1sTDvPqqeCstEpvgmZSMyPXXUrkf6YVWcFl5asvIpa5k/edit?usp=sharing"

# Dark-grey hex so dashed divider roles blend cleanly on Discord dark mode
DIV_COL = 0x2B2D31

# Complete USMC Role Blueprint (Top -> Bottom)
# Format: (RoleName, HexColor, Hoist, TierTag, AdminPerm, ModPerm)
USMC_ROLES = [
    # --- OWNERSHIP & ROCKY'S MILITARY OVERSIGHT ---
    ("-----------Corps Oversight-----------", DIV_COL, False, "div", False, False),
    ("Founder", 0x9B59B6, True, "owner", True, True),
    ("Co-Founder", 0x2ECC71, True, "owner", True, True),
    ("Rocky's Military HQ", 0xF1C40F, True, "owner", True, True),
    ("Developer", 0xE67E22, True, "owner", False, True),

    # --- HEADQUARTERS MARINE CORPS (GENERAL OFFICERS) ---
    ("--------Marine Corps Command--------", DIV_COL, False, "div", False, False),
    ("[CMC] Commandant of the Marine Corps", 0xC0392B, True, "hqmc", True, True),
    ("[ACMC] Assistant Commandant", 0xD35400, True, "hqmc", False, True),
    ("[SMMC] SgtMaj of the Marine Corps", 0xE67E22, True, "hqmc", False, True),
    ("[O-10] General", 0xF1C40F, True, "hqmc", False, True),
    ("[O-9] Lieutenant General", 0xF1C40F, True, "hqmc", False, True),
    ("[O-8] Major General", 0xD4AC0D, True, "hqmc", False, True),
    ("[O-7] Brigadier General", 0xD4AC0D, True, "hqmc", False, True),

    # --- COMMISSIONED OFFICERS ---
    ("--------Commissioned Officers-------", DIV_COL, False, "div", False, False),
    ("[O-6] Colonel", 0x2E86C1, True, "officer", False, True),
    ("[O-5] Lieutenant Colonel", 0x2E86C1, True, "officer", False, True),
    ("[O-4] Major", 0x3498DB, True, "officer", False, False),
    ("[O-3] Captain", 0x3498DB, True, "officer", False, False),
    ("[O-2] First Lieutenant", 0x5DADE2, True, "officer", False, False),
    ("[O-1] Second Lieutenant", 0x85C1E9, True, "officer", False, False),

    # --- WARRANT & STAFF NCOs ---
    ("--------Staff NCOs & Warrant--------", DIV_COL, False, "div", False, False),
    ("[CWO] Chief Warrant Officer", 0x1ABC9C, True, "snco", False, False),
    ("[E-9] Sergeant Major", 0x16A085, True, "snco", False, False),
    ("[E-9] Master Gunnery Sergeant", 0x16A085, True, "snco", False, False),
    ("[E-8] First Sergeant", 0x27AE60, True, "snco", False, False),
    ("[E-8] Master Sergeant", 0x27AE60, True, "snco", False, False),
    ("[E-7] Gunnery Sergeant", 0x2ECC71, True, "snco", False, False),
    ("[E-6] Staff Sergeant", 0x2ECC71, True, "snco", False, False),

    # --- NCOs & ENLISTED MARINES ---
    ("-----------Enlisted Marines----------", DIV_COL, False, "div", False, False),
    ("[E-5] Sergeant", 0x52BE80, True, "enlisted", False, False),
    ("[E-4] Corporal", 0x52BE80, False, "enlisted", False, False),
    ("[E-3] Lance Corporal", 0x7DCEA0, False, "enlisted", False, False),
    ("[E-2] Private First Class", 0x7DCEA0, False, "enlisted", False, False),
    ("[E-1] Private", 0xA9DFBF, False, "enlisted", False, False),
    ("[RCT] Marine Recruit", 0xBDC3C7, False, "enlisted", False, False),

    # --- SPECIALIZED USMC UNITS & DETACHMENTS ---
    ("---------Marine Detachments---------", DIV_COL, False, "div", False, False),
    ("MARSOC Raiders", 0x1C2833, False, "u_marsoc", False, False),
    ("Force Recon", 0x2E4053, False, "u_recon", False, False),
    ("Marine Aviation Wing", 0x206694, False, "u_air", False, False),
    ("MP Battalion", 0x992D22, False, "u_mp", False, False),
    ("MCRD Drill Instructor", 0x7D6608, False, "u_di", False, False),

    # --- COMMUNITY & STATUS ---
    ("-------------Community--------------", DIV_COL, False, "div", False, False),
    ("Verified Marine", 0x99AAB5, False, "comm", False, False),
    ("Allied Personnel", 0x7F8C8D, False, "comm", False, False),
    ("On LOA", 0x566573, False, "comm", False, False),
]

# Sleek Aesthetic Tree-Styled USMC Categories & Pre-Locked Channels
# Format: (CategoryName, AccessMode, [(ChannelName, "text"|"voice"), ...])
USMC_CHANNELS = [
    ("✦ ━━〔 🦅 USMC HEADQUARTERS 〕━━ ✦", "readonly", [
        ("╭・📜・rules-and-ucmj", "text"),
        ("┃・📢・corps-announcements", "text"),
        ("┃・🎖️・chain-of-command", "text"),
        ("┃・🚀・deployments-ssu", "text"),
        ("┃・📋・boot-camp-and-tryouts", "text"),
        ("╰・🔗・important-links", "text"),
    ]),
    ("✦ ━━〔 💬 ENLISTMENT & PUBLIC 〕━━ ✦", "public", [
        ("╭・✅・verify", "text"),
        ("┃・🪖・enlistment-info", "text"),
        ("┃・💬・public-chat", "text"),
        ("┃・📸・media-and-clips", "text"),
        ("┃・🤖・bot-commands", "text"),
        ("╰・🎫・support-tickets", "text"),
    ]),
    ("✦ ━━〔 ⭐ CORPS COMMAND (HQMC) 〕━━ ✦", "hqmc", [
        ("╭・⭐・hqmc-command-chat", "text"),
        ("┃・📊・promotions-and-audits", "text"),
        ("╰・🚨・internal-affairs", "text"),
        ("🔊 HQMC War Room", "voice"),
    ]),
    ("✦ ━━〔 ⚔️ OFFICER CORPS 〕━━ ✦", "officer", [
        ("╭・⚔️・officers-lounge", "text"),
        ("╰・🗺️・operation-planning", "text"),
        ("🔊 Officer Briefing", "voice"),
    ]),
    ("✦ ━━〔 🛡️ SNCO & DRILL INSTRUCTORS 〕━━ ✦", "snco", [
        ("╭・🛡️・snco-quarters", "text"),
        ("┃・🎓・mcrd-bootcamp-logs", "text"),
        ("╰・📝・promotion-recs", "text"),
        ("🔊 Drill Instructor Comms", "voice"),
    ]),
    ("✦ ━━〔 🪖 MARINE BARRACKS 〕━━ ✦", "enlisted", [
        ("╭・🪖・enlisted-mess-hall", "text"),
        ("┃・📅・patrol-and-duty-logs", "text"),
        ("╰・🏖️・loa-requests", "text"),
        ("🔊 Squad Alpha Comms", "voice"),
        ("🔊 Squad Bravo Comms", "voice"),
    ]),
    ("✦ ━━〔 ☠️ SPECIALIZED DETACHMENTS 〕━━ ✦", "units", [
        ("╭・☠️・marsoc-raiders", "text"),
        ("┃・🎯・force-recon", "text"),
        ("┃・✈️・marine-aviation-wing", "text"),
        ("╰・🚔・mp-battalion", "text"),
        ("🔊 Spec-Ops Tactical Comms", "voice"),
    ]),
    ("✦ ━━〔 🗄️ STAFF & BOT LOGS 〕━━ ✦", "logs", [
        ("╭・🛠️・bot-and-setup", "text"),
        ("┃・🔗・rowifi-sync-logs", "text"),
        ("╰・📜・mod-audit-logs", "text"),
    ]),
]


# =====================================================================
# 1. 24/7 KEEP-ALIVE WEB SERVER (RENDER READY)
# =====================================================================
async def run_web():
    """Serves health checks so Render or Uptime monitors keep the bot online."""
    app = web.Application()
    fn = lambda r: web.Response(text=f"Rocky's Military USMC Builder | Up:{int((time.time()-START_TIME)//60)}m | {BOT_STATUS}")
    app.router.add_get("/", fn)
    app.router.add_get("/health", fn)
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", int(os.environ.get("PORT", 10000))).start()


async def self_ping():
    await asyncio.sleep(25)
    url = os.environ.get("RENDER_EXTERNAL_URL") or f"http://127.0.0.1:{os.environ.get('PORT', 10000)}/"
    async with aiohttp.ClientSession() as s:
        while True:
            try:
                async with s.get(url, timeout=10):
                    pass
            except Exception:
                pass
            await asyncio.sleep(240)


# =====================================================================
# 2. CORE USMC ROLE & LOCKED CHANNEL BUILDER ENGINE
# =====================================================================
async def create_usmc_roles(guild: discord.Guild) -> tuple[dict[str, list[discord.Role]], int]:
    """Creates all USMC roles & dashed dividers in Top-to-Bottom hierarchy order."""
    existing = {r.name: r for r in guild.roles}
    tiers: dict[str, list[discord.Role]] = {}
    created = 0

    for name, hex_col, hoist, tier, is_adm, is_mod in USMC_ROLES:
        role = existing.get(name)
        if not role:
            perms = discord.Permissions.none()
            if is_adm:
                perms = discord.Permissions(administrator=True)
            elif is_mod:
                perms = discord.Permissions(
                    manage_messages=True,
                    kick_members=True,
                    moderate_members=True,
                    manage_nicknames=True,
                    mute_members=True,
                    move_members=True,
                )
            try:
                role = await guild.create_role(
                    name=name,
                    color=discord.Color(hex_col),
                    hoist=hoist,
                    mentionable=(tier != "div"),
                    permissions=perms,
                    reason="Rocky's Military USMC Auto-Builder",
                )
                created += 1
                await asyncio.sleep(0.35)
            except Exception as e:
                print(f"Role error ({name}): {e}")
                continue
        tiers.setdefault(tier, []).append(role)

    # Stack roles cleanly in exact Top -> Bottom order directly under the Bot's highest role
    try:
        top_pos = max(1, guild.me.top_role.position - 1)
        ordered = [r for name, *_ in USMC_ROLES for r in guild.roles if r.name == name]
        positions, cur = {}, top_pos
        for r in ordered:
            if cur >= 1 and r.position < guild.me.top_role.position:
                positions[r] = cur
                cur -= 1
        if positions:
            await guild.edit_role_positions(positions=positions)
    except Exception:
        pass

    return tiers, created


def build_usmc_overwrites(guild: discord.Guild, mode: str, tiers: dict[str, list[discord.Role]]) -> dict:
    """Computes clean rank-based permission locks for every USMC category."""
    def rf(*keys: str) -> list[discord.Role]:
        return [r for k in keys for r in tiers.get(k, [])]

    ow = {
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True, connect=True),
    }
    rw = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True, attach_files=True, connect=True, speak=True)

    if mode == "public":
        ow[guild.default_role] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)
        return ow

    if mode == "readonly":
        ow[guild.default_role] = discord.PermissionOverwrite(view_channel=True, send_messages=False, read_message_history=True)
        for r in rf("owner", "hqmc"):
            ow[r] = rw
        return ow

    ow[guild.default_role] = discord.PermissionOverwrite(view_channel=False, connect=False)
    access_map = {
        "hqmc": ("owner", "hqmc"),
        "logs": ("owner", "hqmc"),
        "officer": ("owner", "hqmc", "officer"),
        "snco": ("owner", "hqmc", "officer", "snco", "u_di"),
        "enlisted": ("owner", "hqmc", "officer", "snco", "enlisted"),
        "units": ("owner", "hqmc", "u_marsoc", "u_recon", "u_air", "u_mp"),
    }
    for r in rf(*access_map.get(mode, ("owner",))):
        ow[r] = rw
    return ow


def build_unit_channel_overwrites(guild: discord.Guild, ch_name: str, tiers: dict[str, list[discord.Role]]) -> dict | None:
    """Locks each individual Detachment channel strictly to its own Unit Role + HQMC."""
    unit_map = {
        "marsoc": "u_marsoc",
        "force-recon": "u_recon",
        "aviation": "u_air",
        "mp-battalion": "u_mp",
    }
    for kw, tier_key in unit_map.items():
        if kw in ch_name:
            ow = {
                guild.default_role: discord.PermissionOverwrite(view_channel=False),
                guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True),
            }
            rw = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True, attach_files=True)
            for k in ("owner", "hqmc", tier_key):
                for r in tiers.get(k, []):
                    ow[r] = rw
            return ow
    return None


async def create_usmc_channels(guild: discord.Guild, tiers: dict[str, list[discord.Role]]) -> tuple[int, discord.TextChannel | None, discord.TextChannel | None]:
    """Creates all 8 USMC categories, locked text channels & tactical voice rooms."""
    existing_cats = {c.name: c for c in guild.categories}
    created_cnt = 0
    coc_ch, links_ch = None, None

    for cat_name, mode, ch_list in USMC_CHANNELS:
        ow = build_usmc_overwrites(guild, mode, tiers)
        cat = existing_cats.get(cat_name)
        if not cat:
            try:
                cat = await guild.create_category(name=cat_name, overwrites=ow, reason="USMC Auto-Builder")
                created_cnt += 1
                await asyncio.sleep(0.35)
            except Exception as e:
                print(f"Category error ({cat_name}): {e}")
                continue

        ex_names = {ch.name for ch in cat.channels}
        for ch_name, ch_type in ch_list:
            if ch_name in ex_names:
                continue
            ch_ow = build_unit_channel_overwrites(guild, ch_name, tiers) or ow
            try:
                if ch_type == "voice":
                    await guild.create_voice_channel(name=ch_name, category=cat, overwrites=ch_ow)
                else:
                    nch = await guild.create_text_channel(name=ch_name, category=cat, overwrites=ch_ow)
                    if "chain-of-command" in ch_name:
                        coc_ch = nch
                    elif "important-links" in ch_name:
                        links_ch = nch
                created_cnt += 1
                await asyncio.sleep(0.35)
            except Exception as e:
                print(f"Channel error ({ch_name}): {e}")

    return created_cnt, coc_ch, links_ch


# =====================================================================
# 3. BOT CLIENT & SLASH COMMANDS
# =====================================================================
class USMCBuilderBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents, help_command=None)
        self._synced = False

    async def setup_hook(self):
        if not self._synced:
            try:
                await self.tree.sync()
                self._synced = True
            except Exception as e:
                print(f"Sync notice: {e}")

    async def on_ready(self):
        global BOT_STATUS
        BOT_STATUS = f"ONLINE as {self.user}"
        print(f"✅ USMC Marines Auto-Builder Bot ONLINE as {self.user}")
        try:
            await self.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="Semper Fidelis • /build_usmc 🦅"))
        except Exception:
            pass


def reg_cmds(bot: USMCBuilderBot):
    @bot.tree.command(name="build_usmc", description="Auto-build the complete Rocky's Military USMC Server (40+ Roles, Dividers & 8 Locked Categories)!")
    async def s_build(i: discord.Interaction, usmc_group_url: str = "", wipe_existing_channels: bool = False):
        if not i.user.guild_permissions.administrator:
            return await i.response.send_message("❌ Administrators only.", ephemeral=True)
        if usmc_group_url and not usmc_group_url.strip().startswith(("http://", "https://")):
            return await i.response.send_message("❌ `usmc_group_url` must start with `https://`.", ephemeral=True)

        await i.response.send_message(
            "🦅 **Building your Rocky's Military — USMC Marines Server now...**\n"
            "⏳ Creating **40+ authentic USMC roles & dashed dividers** (`HQMC`, `Officers`, `Staff NCOs`, `Enlisted`, `MARSOC`, `Force Recon`, `Aviation`, `MCRD`) "
            "+ **8 pre-locked aesthetic categories** (~40 seconds)..."
        )
        g = i.guild

        if wipe_existing_channels:
            for ch in list(g.channels):
                if ch.id != i.channel.id:
                    try:
                        await ch.delete(reason="USMC Fresh Server Build")
                        await asyncio.sleep(0.3)
                    except Exception:
                        pass

        tiers, r_cnt = await create_usmc_roles(g)
        c_cnt, coc_ch, links_ch = await create_usmc_channels(g, tiers)

        # Auto-post Official USMC Chain of Command Board
        if coc_ch:
            coc_emb = discord.Embed(
                title="🦅 UNITED STATES MARINE CORPS — CHAIN OF COMMAND",
                description=(
                    "*Semper Fidelis — Official Branch of **Rocky's Military***\n\n"
                    "**⭐ MARINE CORPS COMMAND (HQMC)**\n"
                    "`[CMC] Commandant` ➔ `[ACMC] Assistant Commandant` ➔ `[SMMC] SgtMaj of the Marine Corps`\n"
                    "`[O-10] General` ➔ `[O-9] Lt. General` ➔ `[O-8] Maj. General` ➔ `[O-7] Brig. General`\n\n"
                    "**⚔️ COMMISSIONED OFFICERS**\n"
                    "`[O-6] Colonel` ➔ `[O-5] Lt. Colonel` ➔ `[O-4] Major` ➔ `[O-3] Captain` ➔ `[O-2] 1st Lt.` ➔ `[O-1] 2nd Lt.`\n\n"
                    "**🛡️ WARRANT & STAFF NCOs**\n"
                    "`[CWO]` ➔ `[E-9] SgtMaj / MGySgt` ➔ `[E-8] 1stSgt / MSgt` ➔ `[E-7] GySgt` ➔ `[E-6] SSgt`\n\n"
                    "**🪖 ENLISTED MARINES**\n"
                    "`[E-5] Sergeant` ➔ `[E-4] Corporal` ➔ `[E-3] Lance Corporal` ➔ `[E-2] PFC` ➔ `[E-1] Private` ➔ `[RCT] Recruit`\n\n"
                    "**☠️ SPECIALIZED DETACHMENTS**\n"
                    "`MARSOC Raiders` • `Force Recon` • `Marine Aviation Wing` • `MP Battalion` • `MCRD Drill Instructors`"
                ),
                color=discord.Color.from_rgb(192, 57, 43),
            )
            coc_emb.set_footer(text="Rocky's Military — United States Marine Corps • Semper Fidelis")
            try:
                await coc_ch.send(embed=coc_emb)
            except Exception:
                pass

        # Auto-post Official Rocky's Military + USMC Links Card
        if links_ch:
            l_emb = discord.Embed(
                title="✦ USMC MARINES — OFFICIAL LINKS HUB ✦",
                description=(
                    "╭・🪖 **Main Army Group:** [Rocky's Military (`35341277`)](https://www.roblox.com/groups/35341277)\n"
                    f"┃・📄 **Code of Conduct:** [Official 15 Rules Document]({RULES_DOC_URL})\n"
                    + (f"╰・🦅 **USMC Division Group:** [Join USMC on Roblox]({usmc_group_url.strip()})" if usmc_group_url else "╰・🦅 **Branch:** *United States Marine Corps — Semper Fidelis*")
                ),
                color=discord.Color.from_rgb(43, 45, 49),
            )
            view = discord.ui.View(timeout=None)
            view.add_item(discord.ui.Button(label="Rocky's Military Group", style=discord.ButtonStyle.link, emoji="🪖", url=ROBLOX_GROUP_URL))
            view.add_item(discord.ui.Button(label="Official 15 Rules", style=discord.ButtonStyle.link, emoji="📄", url=RULES_DOC_URL))
            if usmc_group_url:
                view.add_item(discord.ui.Button(label="USMC Roblox Group", style=discord.ButtonStyle.link, emoji="🦅", url=usmc_group_url.strip()))
            try:
                await links_ch.send(embed=l_emb, view=view)
            except Exception:
                pass

        await i.channel.send(
            f"✅ **USMC MARINES SERVER BUILD COMPLETE! (Semper Fidelis 🦅)**\n"
            f"🎭 **USMC Roles & Dashed Dividers Created:** `{r_cnt}`\n"
            f"📁 **Categories, Locked Channels & Squad Voice Comms Created:** `{c_cnt}`\n"
            f"🔒 **Auto-Locked:** `MARSOC`, `Force Recon`, `Aviation Wing`, and `MP Battalion` each have their own private channel locked strictly to their unit role + HQMC!\n"
            f"*(Make sure my Bot Role was dragged to the #1 top spot so all roles stacked in exact rank order!)*"
        )

    @bot.tree.command(name="build_usmc_roles", description="Create ONLY the 40+ USMC Roles & Dashed Dividers")
    async def s_roles(i: discord.Interaction):
        if not i.user.guild_permissions.administrator:
            return await i.response.send_message("❌ Administrators only.", ephemeral=True)
        await i.response.send_message("🎭 Creating all 40+ USMC ranks, units & dashed dividers... (~20s)")
        _, r_cnt = await create_usmc_roles(i.guild)
        await i.channel.send(f"✅ Created **`{r_cnt}`** USMC roles & dashed dividers!")

    @bot.tree.command(name="build_usmc_channels", description="Create ONLY the 8 pre-locked USMC categories & channels (uses existing roles)")
    async def s_chans(i: discord.Interaction):
        if not i.user.guild_permissions.administrator:
            return await i.response.send_message("❌ Administrators only.", ephemeral=True)
        await i.response.send_message("📁 Creating all 8 pre-locked USMC categories & channels... (~20s)")
        by_name = {r.name: r for r in i.guild.roles}
        tiers: dict[str, list[discord.Role]] = {}
        for name, _, _, tier, *_ in USMC_ROLES:
            if name in by_name:
                tiers.setdefault(tier, []).append(by_name[name])
        c_cnt, _, _ = await create_usmc_channels(i.guild, tiers)
        await i.channel.send(f"✅ Created **`{c_cnt}`** USMC categories & channels!")


# =====================================================================
# 4. MAIN ENTRYPOINT (24/7 + 429 AUTO-RETRY)
# =====================================================================
async def main():
    global BOT_STATUS
    await run_web()
    asyncio.create_task(self_ping())
    if not TOKEN:
        BOT_STATUS = "MISSING BOT_TOKEN"
        print("❌ ERROR: Add BOT_TOKEN in Environment Variables!")
        while True:
            await asyncio.sleep(3600)
    w = 90
    while True:
        bot = USMCBuilderBot()
        reg_cmds(bot)
        try:
            await bot.start(TOKEN)
            break
        except discord.HTTPException as e:
            await bot.close()
            if e.status == 429:
                BOT_STATUS = f"429 wait {w}s"
                await asyncio.sleep(w)
                w = min(w + 60, 300)
            else:
                await asyncio.sleep(60)
        except Exception as e:
            await bot.close()
            BOT_STATUS = f"Retry ({type(e).__name__})"
            await asyncio.sleep(60)


if __name__ == "__main__":
    asyncio.run(main())
    

r6_counters = {
    # =========================================================================
    # --- ATTACKERS ---
    # =========================================================================
    "Thermite": {
        "role": "Hard Breacher",
        "counters": ["Bandit", "Kaid", "Mute", "Tubarao"],
        "description": "Bandit and Kaid can destroy his charges with electricity, Mute jams the signal, and Tubarao freezes the wall to pause the charge detonation."
    },
    "Ace": {
        "role": "Hard Breacher",
        "counters": ["Bandit", "Kaid", "Mute", "Tubarao", "Jäger", "Wamai"],
        "description": "His SELMA charges are stopped by electricity, signal jammers, or freezing. Because they are thrown, they can also be intercepted mid-air by Jäger and Wamai."
    },
    "Hibana": {
        "role": "Hard Breacher",
        "counters": ["Bandit", "Kaid", "Mute", "Jäger", "Wamai"],
        "description": "Her X-KAIROS pellets can be electrified or jammed, but they can also be shot mid-air by Jäger's ADS or caught by Wamai's Mag-NET."
    },
    "Jäger": {
        "role": "Projectile Defense",
        "counters": ["Fuze", "Thatcher", "Twitch"],
        "description": "His Active Defense Systems (ADS) intercept and destroy airborne projectiles and grenades before they detonate. However, Fuze can overwhelm his devices with sheer numbers, while Thatcher and Twitch can disable or destroy his ADS from a safe distance."
    },
    "Maverick": {
        "role": "Hard Breacher (Torch)",
        "counters": ["Pulse", "Smoke"],
        "description": "Maverick has no electronic counters. However, he is vulnerable while using his torch; Pulse can see him through the wall and Smoke can throw toxic gas through the holes he burns."
    },
    "Striker": {
        "role": "Flexible Attacker (Recruit)",
        "counters": ["Mute", "Jäger", "Wamai"],
        "description": "Since Striker relies entirely on her secondary gadgets, she is countered by generic utility defense that stops projectiles and electronics."
    },
    "Ash": {
        "role": "Entry Fragger / Soft Breach",
        "counters": ["Jäger", "Wamai", "Aruni"],
        "description": "Her Breaching Rounds count as projectiles and are destroyed instantly by Jäger's ADS, Wamai's magnets, or Aruni's laser gates."
    },
    "Zofia": {
        "role": "Soft Breach / Support",
        "counters": ["Jäger", "Wamai", "Aruni", "Mute"],
        "description": "Her grenade launcher is entirely countered by projectile defense (Jäger/Wamai/Aruni). Mute blocks her electronic optics if she gets too close."
    },
    "Buck": {
        "role": "Vertical Play / Soft Breach",
        "counters": ["Pulse", "Castle", "Solis"],
        "description": "When Buck plays vertically (shooting floors/ceilings), Pulse can see him from below and Solis can track his active gadget. Castle barricades also resist his Skeleton Key shotgun better."
    },
    "Sledge": {
        "role": "Vertical Play / Soft Breach",
        "counters": ["Pulse", "Solis", "Fenrir"],
        "description": "Sledge must get close to strike. Pulse and Solis can easily track and counter him from below, and Fenrir's gas makes him an easy target."
    },
    "Fuze": {
        "role": "Soft Breach / Utility Clear",
        "counters": ["Jäger", "Wamai", "Pulse", "Castle"],
        "description": "Jäger and Wamai stop the cluster sub-grenades. Pulse can shoot Fuze through the wall/ceiling while he deploys his charge, and Castle panels make his planting sound more distinct."
    },
    "Glaz": {
        "role": "Sniper / Smoke Push",
        "counters": ["Warden"],
        "description": "Glaz relies heavily on smoke cover to spot enemies. Warden can activate his smart glasses to see right through the smoke and counter Glaz."
    },
    "Kali": {
        "role": "Sniper / Utility Clear",
        "counters": ["Jäger", "Wamai", "Aruni"],
        "description": "Her underslung explosive lance is a projectile that can be caught or destroyed in mid-air before it impacts the surface."
    },
    "Twitch": {
        "role": "Intel / Utility Clear",
        "counters": ["Mute", "Mozzie", "Solis"],
        "description": "Her Shock Drones get trapped by Mute jammers. Mozzie can hack them to take total control, and Solis can spot Twitch drones easily through walls."
    },
    "Thatcher": {
        "role": "Support / Anti-Electronics",
        "counters": ["Jäger", "Wamai", "Aruni"],
        "description": "His EMP grenades are projectiles. If thrown carelessly, they will be intercepted by Jäger, Wamai, or Aruni before they can detonate."
    },
    "IQ": {
        "role": "Intel / Anti-Electronics",
        "counters": ["Solis", "Pulse"],
        "description": "While IQ can detect electronics, Solis and Pulse can also see her when she uses her scanner, turning it into a cat-and-mouse game."
    },
    "Blitz": {
        "role": "Shield / Entry",
        "counters": ["Mute", "Warden", "Oryx", "Lesion", "Kapkan"],
        "description": "Mute jammers disable his shield flash. Warden is immune to the blindness effect. Oryx can tackle him to the ground, and traps (Lesion/Kapkan) force him to slow down."
    },
    "Montagne": {
        "role": "Shield / Intel",
        "counters": ["Smoke", "Lesion", "Oryx", "Ela"],
        "description": "Smoke forces him away using toxic gas. Oryx can charge into him to force his shield to collapse, and Ela's traps heavily disorient him."
    },
    "Osa": {
        "role": "Shield / Angle Holding",
        "counters": ["Smoke", "Tachanka"],
        "description": "Since Osa remains stationary behind her deployed shield, Smoke and Tachanka can easily flush her out or kill her with gas and fire."
    },
    "Jackal": {
        "role": "Roam Clear",
        "counters": ["Caveira", "Mute"],
        "description": "Caveira's 'Silent Step' prevents her from leaving footprints behind. Mute jammers will heavily distort Jackal's visor screen if he gets close."
    },
    "Lion": {
        "role": "Intel / Map Control",
        "counters": ["Mute", "Vigil"],
        "description": "If a defender stands near a Mute jammer or if Vigil has his ERC-7 backpack active, they will not be red-pinged during the drone scan."
    },
    "Finka": {
        "role": "Healer / Support",
        "counters": ["Smoke", "Lesion", "Pulse"],
        "description": "Smoke's toxic gas deals significantly more damage to attackers under the Finka surge (due to increased breathing rate). Lesion's mines instantly cancel the Finka boost."
    },
    "Dokkaebi": {
        "role": "Intel / Roam Clear",
        "counters": ["Mute", "Vigil"],
        "description": "If you stand near a Mute jammer, your phone will not ring when called. Vigil can also activate his ERC-7 Cloak to block incoming calls."
    },
    "Nomad": {
        "role": "Flank Watch",
        "counters": ["Jäger", "Wamai", "Aruni"],
        "description": "Her Airjabs are shot as projectiles and can therefore be destroyed by Jäger, Wamai, or Aruni before sticking to a surface."
    },
    "Gridlock": {
        "role": "Flank Watch / Area Denial",
        "counters": ["Aruni", "Jäger"],
        "description": "Her rolling Trax stingers can be intercepted in the air by Jäger or Aruni before they manage to deploy across the floor."
    },
    "Amaru": {
        "role": "Entry / Rush",
        "counters": ["Kapkan", "Frost", "Azami", "Castle"],
        "description": "Frost mats or Kapkan traps in windows damage Amaru instantly when she flies in. Castle and Azami can barricade windows to block her grapple entry entirely."
    },
    "Iana": {
        "role": "Intel / Bait",
        "counters": ["Mute", "Maestro", "Mozzie"],
        "description": "Her Gemini hologram is instantly destroyed if it enters a Mute jammer's radius. Maestro can zap it with his laser, and Mozzie blocks its pathway."
    },
    "Zero": {
        "role": "Intel / Utility Clear",
        "counters": ["Mute", "Kaid", "Bandit", "Solis"],
        "description": "His Argus cameras are jammed by Mute. If fired onto a wall electrified by Bandit or Kaid, they are destroyed instantly. Solis can spot them easily using her scanner."
    },
    "Flores": {
        "role": "Utility Clear / Flush",
        "counters": ["Mute", "Mozzie", "Solis"],
        "description": "Mute and Mozzie stop his Ratero drones from driving further, and Solis can track them through walls to warn her team."
    },
    "Sens": {
        "role": "Line of Sight Denial",
        "counters": ["Warden", "Maestro"],
        "description": "Sens creates a wall of light projection. Warden can see straight through it with his glasses, and Maestro cameras are completely unaffected by it."
    },
    "Grim": {
        "role": "Intel / Area Denial",
        "counters": ["Jäger", "Wamai", "Aruni", "Mute"],
        "description": "His Kawan hives are fired as projectiles and are stopped by Jäger/Wamai/Aruni. Standing in a Mute jammer prevents you from being pinged by the swarm."
    },
    "Brava": {
        "role": "Intel / Counter-Intel",
        "counters": ["Mozzie", "Mute", "Solis"],
        "description": "If Mozzie hacks an active Kludge drone, he can use it back against the attackers. Mute stops them dead, and Solis hunts them down effortlessly."
    },
    "Ram": {
        "role": "Vertical Play / Destruction",
        "counters": ["Solis", "Pulse"],
        "description": "Her massive BU-GI auto-breachers are extremely loud and show up clearly on Solis's scanner. Pulse can also easily track Ram's position vertically."
    },
    "Deimos": {
        "role": "Intel / Anti-Roamer",
        "counters": ["Mute", "Vigil", "Tubarao"
        ""],
        "description": "Vigil's ERC-7 makes him completely hidden from Deimos's tracking scan. Mute blocks the tracking within his radius, and Tubarao freezes the effect entirely."
    },

    # =========================================================================
    # --- DEFENDERS ---
    # =========================================================================
    "Smoke": {
        "role": "Area Denial / Anchor",
        "counters": ["Glaz"],
        "description": "Smoke aims to delay late-round pushes. Glaz is the only attacker who profits from this chaos because he can see through smoke and gas clouds using his thermal scope."
    },
    "Mute": {
        "role": "Intel Denial / Anti-Breach",
        "counters": ["Thatcher", "Twitch", "IQ", "Flores"],
        "description": "Thatcher destroys his jammers effortlessly, IQ can see them through surfaces, while Twitch and Flores can destroy them from a safe distance."
    },
    "Castle": {
        "role": "Site Setup / Time Waste",
        "counters": ["Sledge", "Ash", "Zofia", "Flores", "Ram"],
        "description": "Sledge breaks his armor panels down with a single hammer swing. Ash, Zofia, Flores, and Ram can all blow them apart from a distance."
    },
    "Pulse": {
        "role": "Intel / C4 From Below",
        "counters": ["IQ", "Dokkaebi", "Jackal"],
        "description": "IQ detects Pulse's cardiac monitor from a further range than he can detect her. Dokkaebi and Jackal make it very difficult for him to safely roam or hide beneath the site."
    },
    "Doc": {
        "role": "Healer / Anchor",
        "counters": ["Glaz", "Kali"],
        "description": "Doc can heal up from bodily damage. Snipers like Glaz and Kali who aim for the head (or deal massive raw damage) will put him down before he has a chance to self-revive."
    },
    "Rook": {
        "role": "Armor Buff / Team Support",
        "counters": ["Glaz", "Kali"],
        "description": "His armor plates help survive torso shots but provide zero protection against instant-kill headshots from precision marksmen like Glaz and Kali."
    },
    "Kapkan": {
        "role": "Trap",
        "counters": ["IQ", "Twitch", "Brava", "Flores"],
        "description": "IQ can see his entry denial traps instantly. Twitch and Flores can shoot or blow them up, and Brava can hack them to deal damage to the defenders instead."
    },
    "Tachanka": {
        "role": "Area Denial",
        "counters": ["Blitz", "Montagne", "Glaz"],
        "description": "Shield operators like Blitz and Montagne can aggressively push him while his launcher is drawn, and Glaz can see him through the fire smoke."
    },
    "Jäger": {
        "role": "Projectile Defense",
        "counters": ["Fuze", "Thatcher", "Twitch"],
        "description": "Fuze sends in so many sub-grenades that Jäger's ADS systems get completely overwhelmed. Thatcher and Twitch can disable or shoot his devices from the outside."
    },
    "Bandit": {
        "role": "Anti-Breach",
        "counters": ["Thatcher", "Kali", "Twitch", "Flores", "Maverick"],
        "description": "Thatcher's EMP disables his batteries, Kali destroys them right through the wall, and Maverick can melt a hole to shoot him during a 'Bandit-trick' attempt."
    },
    "Frost": {
        "role": "Trap",
        "counters": ["Amaru"],
        "description": "Because Frost's Welcome Mats are completely mechanical, they cannot be detected electronically. However, she specifically counters Amaru, who often zips blindly through windows."
    },
    "Valkyrie": {
        "role": "Intel / Cameras",
        "counters": ["IQ", "Dokkaebi", "Brava"],
        "description": "IQ detects her hidden Black Eye cameras immediately. Dokkaebi can hack them to give attackers visual access, and Brava can steal control of them completely."
    },
    "Caveira": {
        "role": "Roamer / Interrogation",
        "counters": ["Jackal", "Lion", "Dokkaebi"],
        "description": "Jackal tracks her footprints, while Lion and Dokkaebi make it extremely difficult for her to safely rotate or hide across the map."
    },
    "Echo": {
        "role": "Intel / Plant Denial",
        "counters": ["IQ", "Twitch", "Brava", "Thatcher"],
        "description": "His ceiling-mounted Yokai drones are easily detected by IQ. Brava can hack them to turn Echo's acoustic bursts against the defending team."
    },
    "Mira": {
        "role": "Anchor / Intel",
        "counters": ["Twitch", "Hibana", "Ace", "Maverick", "Brava"],
        "description": "Twitch and Brava can pop the pressurized gas canister to drop the mirror window. Hibana and Ace can blast the mirror frame right off the wall from the outside."
    },
    "Lesion": {
        "role": "Trap / Intel",
        "counters": ["IQ", "Twitch", "Finka"],
        "description": "IQ can see his cloaked Gu-mines in the ground, Twitch can pop them from afar, and Finka can cleanse the toxin effect on afflicted teammates."
    },
    "Ela": {
        "role": "Roamer / Trap",
        "counters": ["IQ", "Thatcher", "Twitch"],
        "description": "IQ locates her Grzmot mines hidden above doorframes, Thatcher disables them, and Twitch can shoot them down from a safe distance."
    },
    "Vigil": {
        "role": "Roaming Intel Denial",
        "counters": ["IQ", "Grim", "Jackal"],
        "description": "IQ can spot Vigil on her scanner whenever his electronic camouflage cloak is active. Jackal can still scan his footprints on the ground, and Grim can ping his location."
    },
    "Capitao": {
        "role": "Area Denial / Support",
        "counters": ["Jäger", "Wamai", "Aruni"],
        "description": "His Tactical Crossbow fires asphyxiation (fire) and micro-smoke bolts. Since these bolts are mechanically shot and do not count as standard airborne projectiles, they bypass Wamai's Mag-NETs and Jäger's ADS entirely. However, the physical bolts can still be blocked if shot directly into Aruni's laser gates."
    },
    "Maestro": {
        "role": "Intel / Laser Denial",
        "counters": ["Sledge", "Ash", "Thatcher", "Brava", "Twitch"],
        "description": "Sledge shatters his bulletproof Evil Eyes using his tactical hammer. Brava can hack them to give attackers total control of the thermal camera and laser turret."
    },
    "Alibi": {
        "role": "Intel / Bait",
        "counters": ["Twitch", "Thatcher", "IQ"],
        "description": "IQ spots the electronic projector base at the bottom of her Prismas instantly, and Twitch can easily shoot them out from a distance."
    },
    "Clash": {
        "role": "Shield / Crowd Control", 
        "counters": ["Thatcher", "Kali", "Nomad", "Capitao"],
        "description": "Thatcher disables her CCE shield taser. Kali's rifle forcing her shield to sway aside. Nomad knocks her onto the ground, and Capitao burns her out using asphyxiation bolts."
    },
    "Kaid": {
        "role": "Anti-Breach",
        "counters": ["Thatcher", "Kali", "Twitch", "IQ", "Maverick"],
        "description": "IQ excels here because she can find his hidden Electroclaws through floors and ceilings. Thatcher and Kali can clear them safely from the outside."
    },
    "Mozzie": {
        "role": "Intel Denial",
        "counters": ["IQ", "Thatcher", "Gridlock"],
        "description": "IQ detects his hidden Pest bots inside doorways. Gridlock's spikes damage Mozzie on the floor when he tries to run around chasing rogue drones."
    },
    "Warden": {
        "role": "Anti-Flash / Anti-Smoke",
        "counters": ["Zofia", "Ash"],
        "description": "Warden counters tactical smoke and flash utilities, so attackers relying on pure kinetic explosive breaching power (like Ash and Zofia) take him down easily."
    },
    "Goyo": {
        "role": "Area Denial / Trap",
        "counters": ["Twitch", "Ash", "Zofia"],
        "description": "His Volcán canisters can be intentionally targeted and detonated from afar by Twitch, Ash, or Zofia whenever a defender stands too close to them."
    },
    "Wamai": {
        "role": "Projectile Defense",
        "counters": ["Thatcher", "Fuze", "Capitao"],
        "description": "Fuze easily overwhelms his Mag-NET deployment capacity. Capitao's crossbow bolts (fire/smoke) do not count as airborne projectiles, so they bypass his magnets completely."
    },
    "Oryx": {
        "role": "Roamer / Soft Breach",
        "counters": ["Gridlock", "Nomad"],
        "description": "Oryx thrives on high mobility. Nomad's Airjabs counter his Remah Dash completely by knocking him flat, and Gridlock spikes restrict his flanking routes."
    },
    "Melusi": {
        "role": "Crowd Control / Intel",
        "counters": ["Twitch", "Thatcher", "Ash", "Zofia"],
        "description": "Her Banshee acoustic units slow down movement but are easily disabled by Thatcher's EMP or blown apart by Twitch, Ash, and Zofia."
    },
    "Aruni": {
        "role": "Area Denial / Projectile Defense",
        "counters": ["Twitch", "Flores", "Fuze"],
        "description": "Her Surya laser gates deactivate temporarily if any item passes through. Twitch and Flores can sacrifice a drone to disable them for free, and Fuze easily overloads them."
    },
    "Thunderbird": {
        "role": "Healer",
        "counters": ["Twitch", "Thatcher"],
        "description": "Her Kóna stations can be temporarily disabled with EMPs or shot by Twitch. If attackers manage to take control of the bomb site, they can also use them to heal up."
    },
    "Thorn": {
        "role": "Trap",
        "counters": ["IQ", "Twitch"],
        "description": "Her Razorbloom shell traps are easily located ahead of time by IQ and can be taken out safely from a distance by Twitch before triggering."
    },
    "Azami": {
        "role": "Site Architecture / Cover",
        "counters": ["Sledge", "Ash", "Zofia", "Flores", "Ram"],
        "description": "Her hardened concrete Kiba Barriers are smashed instantly by Sledge's hammer or remote explosions from Ash, Zofia, Flores, and Ram."
    },
    "Solis": {
        "role": "Intel / Anti-Electronics",
        "counters": ["IQ", "Thatcher"],
        "description": "Solis cannot use her primary weapon while operating her SPEC-IO sensor. IQ can track Solis during this window and shoot her right through soft walls or floors."
    },
    "Fenrir": {
        "role": "Area Denial / Blindness",
        "counters": ["Twitch", "Brava", "Thatcher", "IQ"],
        "description": "IQ locates his F-NATT dread mines, Twitch can shoot them once they open up, and Brava can hack them to blind the defenders instead."
    },
    "Tubarao": {
        "role": "Anti-Breach / Area Denial",
        "counters": ["Twitch", "Thatcher"],
        "description": "His freezing effect on electronic equipment (such as active breach charges) is instantly broken if an EMP from Thatcher or a shock charge from Twitch hits the area."
    },
    "Sentry": {
        "role": "Flexible Defender (Recruit)",
        "counters": ["Thatcher", "Twitch"],
        "description": "Sentry lacks a unique specialized ability and relies entirely on standard issue secondary gadgets, which are easily dealt with by Thatcher or Twitch."
    },
    "Skopós": {
        "role": "Intel / Remote Anchor",
        "counters": ["Brava", "Thatcher", "Twitch"],
        "description": "Brava can hack her inactive pantheon shell robot body to lock it down entirely, and Thatcher's EMP prevents her from transferring her consciousness for a short duration."
    }
}
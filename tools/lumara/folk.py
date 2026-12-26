"""Most of the trainers standing around Lumara. wilds.py finds each of them a place to stand.

One line per trainer, those nearest the entrance first: NAME kind Pokemon,Pokemon | before | beaten | after.
Kinds are listed in wilds.KINDS and levels per area in wilds.LEVELS. A " / " starts a new page of text.
Pairs who battle side by side are written KEY=NAME&NAME, and the second one's own words follow at the end: | before | after.
New trainers go at the end of the last area, so that everybody keeps their number in old saves.
"""
AREAS = {
"ROUTE_201": """
PIP young Skitty | I got my first POKéMON yesterday! Let's see what it does! | It does losing! | I'm still proud of it. Look at that tail!
DOTTY lass Bellsprout,Snubbull | My garden followed me here! It wants to battle! | Oh, they wilted! | SUNKERN naps all day. I'm a little jealous.
JASPER bug Weedle | Bugs are the best! I'll prove it in one battle! | One battle wasn't enough! | This pond is full of bug songs in the evening.
POSY picnic Rowlet | My sandwiches fell in the pond, and LOTAD wears them as a hat now! | Hat's off to you! | The bread kept its shape. Well, for a while.
RUDY camper Wooloo | I live in a tent now! Day one! Come at me! | Day one is going badly. | Mom can see my tent from the kitchen window.
""",
"ROUTE_202": """
CHIP young Rookidee | A SHELLDER bit my finger, so I caught it! | Now it's biting me again! | It lets go if you say please.
SUNNY tubef Finizen,Slowpoke | The sea tickles! Bet your POKéMON are ticklish, too! | Hee hee! We lost! | I'm going to swim to the horizon one day. After my nap.
MARLIN swimm Mareanie | I swim this beach end to end, ten times a day! | Make that nine! | CORALPORT's harbor is just past the trees.
CALLA parasol Budew,Horsea | Keep out of my shade, please. | Oh, now the sun's in my eyes. | A parasol, a breeze and a beach. What more is there?
BARNABY fisher Wiglett,Piplup | I've waited here since sunrise for a big one. Are you a big one? | You're a big one, all right! | WISHIWASHI gets a lot bigger when I'm not looking.
""",
"ROUTE_203": """
TWIGGY bug Metapod,Shelmet | I built a bug hotel! Five stars! Fight the guests! | They checked out! | SHELMET got the room with the view.
MAPLE picnic Slakoth,Foongus | Did you see WHISPERWOOD? The trees in there talk behind your back! | What did they say about you? | They said “shhh”. That's all they ever say.
BUD young Lotad,Lotad | Two LOTAD! One for each hand! | Now my hands are empty! | They take turns sitting on my head.
IVY aroma Paras,Oddish | Follow your nose! It led you to me! | Something smells like defeat. | The best flowers grow where nobody stepped.
LOGAN camper Hippopotas,Toedscool | I've got firewood, matches and a grudge! | Just firewood, then. | I'm not allowed matches. I just said it to sound tough.
FAWN lass Skitty,Skitty | Which one's the cute one? Trick question! They both are! | They're cute even when they faint! | SKITTY chased its tail all the way out of the woods.
RUSSET fanm Minccino,Chinchou | My MINCCINO swept the whole path this morning! | And you swept us! | It won't stop. My house has never been cleaner.
""",
"WHISPERWOOD_SOUTH": """
CLOVER lass Shroomish,Tandemaus | Shh! The trees are whispering! …They say I'll win! | The trees fibbed! | Follow the sandy path, or don't. The woods don't mind.
BEETLE bug Wimpod,Dewpider | Karrablast! Karrablast! Say it with me! | Karra… lost. | They nap in a pile. It's the best thing in the world.
FERRIS camper Bidoof,Golett | I'm playing hide-and-seek with thirty friends. You found me first! | You found my weak spot, too! | I've been hiding since Monday. Do you think they went home?
JUNE picnic Whismur,Cacnea | Halt! This picnic blanket is my kingdom! | The queen has fallen! | You may have one grape. One.
BRAMBLE hiker Nincada,Roggenrola | Woods are just mountains with too much hair! | Close shave! | I prefer rocks. Rocks don't drop things on you.
MOTH bug Surskit,Larvesta | I'm looking for a bug nobody's ever seen! | I didn't see that coming, either! | If nobody's seen it, how will I know it's the one?
SAGE rangerf Baltoy,Natu | WHISPERWOOD is under my watch. Show me you'll be kind to it. | Kind and strong. Good. | Take only pictures. And that item over there, I suppose.
TOBY young Pikachu,Venipede | I found a PIKACHU! I'm never putting it down! | Okay, I'll put it down for a bit. | My arms are tired. It ate a lot of berries.
WILLOW aroma Azurill,Treecko | Breathe in. That's moss, rain and a hint of battle. | And a hint of defeat. | The older the tree, the softer the whisper.
NICO kidm Mareep,Drowzee | My homework is to count the trees. I lost count when you walked in! | One loss. I can count that. | One, two, three… was that one already a three?
PEPPER picnic Lechonk,Chikorita | I packed for three days and got lost in three minutes! | Packed up in three turns! | North is where the moss is. The moss is everywhere!
OAKLEY camper Seedot,Seedot | Acorns! Everywhere! They're all SEEDOT! | Cracked! | I sat on one. It was very polite about it.
LARK bird Noibat,Hoothoot | My birds know every branch in here! | They forgot to duck! | HOOTHOOT sleeps through the day. And through battles.
MYRTLE fanf Igglybuff,Bunnelby | Aren't they precious? No, really, answer me! | Still precious! | I knitted them all scarves. Out they go, in they come, scarves off.
REED fisher Arrokuda,Squirtle | A pond in the middle of the woods! Nobody else knows! …Except you! | Well, keep it quiet. | I threw back the little ones. They were all little ones.
TANSY=MIA&LIA twins Azurill,Igglybuff | You stepped on a twig! We heard it! The whole wood heard it! | We should have tiptoed. | The trees remember footsteps. Yours are nice and light. | Two against one! Well, two against two! | MIA cries when we lose. I don't. My eyes are just wet.
GRUBB maniac Venonat,Karrablast | I trade bugs. I trade stories about bugs. I trade bug jokes! | Bugged out! | What do you call a KARRABLAST in armor? Lucky!
ASPEN acem Goomy,Teddiursa | The deeper woods are no place for beginners. Prove you aren't one! | No beginner at all. | The path ends up ahead. After that, trust your feet.
""",
"WHISPERWOOD_NORTH": """
JUNIPER rangerf Zubat,Sandile | No path from here on! Think you can manage? | You'll manage. | If you keep passing the same pond, that's because it's the same pond.
ROOT hiker Sandygast,Cranidos | I've been walking in circles for a week. My boots love it! | My legs gave out! | It's not lost if you like where you are.
DAPPLE=ELI&FAY couple Nidorino,Nidorina | Light through the leaves, and a battle under them! | A shadow fell over us! | I'm drawing a map. So far it's a very nice tree. | It's our first date, and you walked right into it! | He got us lost on purpose. I'm sure of it. It's sweet.
CRICKET bug Ledyba,Cutiefly | Chirp chirp! That's bug for “battle”! | Chirp… That's bug for “ow”. | My sister speaks bird. Dinner at our place is loud.
THORNE belt Riolu,Mienfoo | I punch trees to train! The trees are winning! | And so are you! | I said sorry to every tree on the way back.
FIDDLE guitar Electrike,Voltorb | I came to the woods to write a song! Listen to verse one! | There's no verse two. | It rhymes “tree” with “tree”. I'm working on it.
OLIVE picnic Meowth,Exeggcute | EXEGGCUTE looks like lunch, but don't you dare! | They scrambled! | We had a talk about it. Nobody gets eaten.
ACORN young Seedot,Glameow | My name's ACORN! My POKéMON's an acorn! We're a team! | Nuts! | One day I'll be a tree. That's what Dad says.
FLORA aroma Ralts,Sunflora | LEADER FEN gave me this SUNFLORA as a bud! | It turned away from me! | LEADER FEN runs through here every morning. You can't keep up. Nobody can.
SPRIG kidm Pawniard,Herdier | My science project is lost in here. So am I. So is my teacher! | I'm losing everything today! | We decided this is the classroom now.
VERN expertm Varoom,Machop | Sixty years I've walked these woods. They've moved the exit twice! | You've walked right through me. | Head for the light between the trees. That's the exit. Or a pond.
MARIGOLD lady Shroodle,Eevee | My shoes are ruined, my dress is ruined and I'm having a wonderful time! | Even better! A ruined battle! | I'm never going back to the garden parties.
HUCK camper Starly,Pidove | I built a raft! Then I found out it's a very small pond! | Sunk! | It floats. It doesn't go anywhere, but it floats.
LICHEN collector Swablu,Clauncher | I collect moss. This is the good moss! | Moss dismissed. | Forty-one kinds! This one's called Gary.
PHOEBE picnic Minccino,Snover | I left a trail of crumbs, and MINCCINO tidied them all up! | It tidied up my chances, too! | We live here now. It's very clean.
HAWK bird Doduo,Vullaby | My birds could show you the way out. Beat them first! | Straight up! That's the way out for birds, anyway. | DODUO can't fly either. We're all walking.
WOODY rangerm Charmander,Trumbeak | I've led nine lost hikers out today. You'd make ten! | You don't look lost at all. | MOSSGROVE TOWN is a short walk from the northern gap.
SYLVIE acef Tynamo,Geodude | You're nearly out. The woods saved their best for last! | They saved it for you, it seems. | The trees went quiet when you won. That's how they clap.
""",
"ROUTE_204": """
ASHLEY picnic Rufflet,Spinda | There's ash in my hair, ash in my shoes and ash in my lunch! | Dust to dust… | Mm. Smoky sandwich.
CLINKER ruin Swinub,Trapinch | This whole mountain used to be on fire! I'm sorry I missed it! | I'm the one who got burned. | CINDER CAVE runs right under us. You can feel it in your feet.
SPARKY young Tadbulb,Archen | Touch this rock! It's warm! Touch my POKéMON! It's shocking! | Zapped by my own team! | My hair didn't use to stand up like this.
RUSTY kindler Slugma,Quilava | I light campfires with my SLUGMA. I light everything with my SLUGMA. | It's gone out! | We don't have a house anymore. It's fine. We like tents. We had tents.
MARLOWE bird Wingull,Swablu | Hot air rises! My birds don't even flap! | They didn't even fight! | SWABLU goes grey up here. I wash it on Sundays.
OPAL battle Clobbopus,Stufful | Hot sand is the best training floor! Quick feet! | Not quick enough! | Hop, hop, hop! See? Now you're training!
GRANT hiker Diglett,Numel | NUMEL never hurries. Neither do I. Take your time losing! | You were quicker about it. | It hasn't noticed the battle's over. Shh.
""",
"CINDER_CAVE_1F": """
SOOT hiker Sandshrew,Tyrunt | Watch your step! The red bits are lava! | I watched my step and forgot my team! | The grey bits are safe. The red bits are very much not.
EMBERLY picnic Elekid,Servine | I'm roasting marshmallows! Want one? Beat me first! | It fell in! | The trick is a very, very long stick.
MAGNUS ruin Unown,Mudbray | There are letters on these walls! Or they're UNOWN! | They were UNOWN! | I thought I'd found a secret message. It said “hello” and flew off.
TINDER kindler Sizzlipede,Darumaka | Who needs a sweater? Follow the glow! | My glow went out! | It's cooler up top, but where's the fun in that?
FERGUS belt Meditite,Pawmo | I train in the hottest cave I could find! It builds character! | It built a headache. | I drink nine bottles of water a day. This is number eight.
ROSALIE lass Vulpix,Linoone | My VULPIX was born in here! She's showing me around! | Tour's over! | She keeps bringing me warm rocks. I have forty now.
PEBBLE young Smoliv,Lickitung | Rock beats scissors! Rock beats everything! | Rock doesn't beat you! | I should have picked paper.
CLEM fisher Corphish,Drizzile | They told me there's a lake of fire down here. What bites in it? | You do! | My line melted. My hook melted. I love it here.
BLAISE guitar Wattrel,Luxio | This cave has the best echo on the island! One, two, three, four! | That was my last encore! | My strings snap in the heat. It adds to the sound.
HESTIA expertf Smoochum,Monferno | I've sat by many fires. This is the biggest. | You burn brighter. | Sit a while, child. Not there! That's lava!
CORBIN monster Charcadet,Corsola | Is that a CHARCADET? A tiny knight made of fire? It's MINE, in case you were wondering! | A noble defeat! | It bows before every battle. I taught it that! It was already doing it.
SIENNA beauty Swirlix,Brionne | A volcano facial is wonderful for the skin. | My mask cracked! | My SWIRLIX smells like caramel now. It's getting smaller.
TORBEN hiker Dwebble,Lileep | The ladder's up ahead. I'm just catching my breath! | Now I need another break! | Three floors down and up again. My knees keep count.
DELLA rangerf Silicobra,Dottler | It gets hotter from here on! Are you ready for that? | You're ready. | Lava light is easy on the eyes. Just don't look for the exit in it.
""",
"CINDER_CAVE_B1F": """
SMOLDER kindler Carkol,Pignite | Welcome to the warm floor! | You cooled it down! | The floor below this one is the hot floor.
RUBEN ruin Geodude,Geodude,Geodude | I dug for gold and found GEODUDE. And GEODUDE. And GEODUDE! | Gone, gone and gone! | I named them all Goldie.
LOTTIE picnic Capsakid,Skiploom | CAPSAKID gets spicier the hotter it is! Careful! | Too mild! | I sprinkle a bit of it on everything. It lets me.
BRICK belt Timburr,Mankey | I break rocks with my head! Watch! | My head hurts… | The rock's fine. I'm going to sit down.
TALLOW hex Bramblin,Honedge | A candle down here never goes out. Isn't that sad? Hee hee! | Poof! | I came to tell ghost stories. The lava kept interrupting.
KENNA battle Crabrawler,Pancham | I run laps around the lava pools! Try and keep up! | You lapped me! | Lap forty, and my shoes are only a little melted!
ORRIN maniac Swadloon,Beautifly | Bugs hate fire. Mine are brave about it! | Bravely beaten! | They're sweating. Can bugs sweat? I'll fan them.
SCORIA hiker Slugma,Slugma | SLUGMA have to keep moving, or they go stiff. Same here! | Stiff as a board! | Walk with me! No? Then walk past me, please.
WESLEY kidm Spoink,Pachirisu | Question one: how hot is lava? Answer: don't test it! | I failed the test! | I wrote “very” and got half a point.
ANSELMA expertf Vulpix,Croagunk | My VULPIX and I have the same hairdresser. The cave. | Blown out! | A bit of ash gives it volume, dear.
GRIFF collector Porygon,Raboot | I collect shiny rocks! Mostly they're just rocks! | You're a gem! | There's a star piece down here somewhere. I can smell it.
HARLOW acem Yamper,Frillish | Only the serious ones come this deep. Are you serious? | Dead serious, I see. | Someone in a pointed hat ran through here. Seemed very sure they were lost.
PIPER lass Spearow,Skiddo | Mom said not to talk to strangers. She didn't say anything about battling them! | Mom was right! | Don't tell Mom where the cave is. She'd love it.
TARN runm Patrat,Chatot | It's a cave marathon! I'm in first place! I'm the only one! | Second place… | I'd stop for water, but there isn't any.
""",
"CINDER_CAVE_B2F": """
CALDERA kindler Houndour,Torracat | The deepest floor! The hottest floor! My favorite floor! | It's just a floor again. | I come down here to dry my laundry. Two seconds!
JARVIS ruin Rockruff,Nosepass | I've got a compass, and it points at my NOSEPASS! | It's pointing at you now! | We've been walking around each other for days.
SELMA picnic Morelull,Litleo | I dropped my mitten, and it turned into smoke! It was my good mitten! | There goes my other mitten. | Why did I bring mittens to a volcano?
BLAZE young Yanma,Spidops | I'm BLAZE! It's a name AND a warning! | Just a name, then. | My brother's called PUDDLE. He gets no respect.
AGNES hex Gastly,Sableye | The flames dance for me. Watch them dance around YOU! | They only sat there! | One of those flames winked at you. I saw it.
HOLT belt Scraggy,Combusken | Sixty push-ups on hot stone! Sixty-one if you lose! | …Sixty-two. | My hands are toast. Well done on both sides.
PETUNIA aroma Tinkatink,Thwackey | Chili flowers! They only grow by the lava! | Too hot to handle! | One petal per pot of soup. Two, and you call for help.
ROCKWELL hiker Phanpy,Boldore | My father dug this tunnel! With a spoon! | He'd have liked you! | He had to be stubborn. Mom still has the spoon.
COLETTE=IDA&OTIS oldies Slowpoke,Numel | I was promised a spa. This is NOT a spa! | We demand a refund! | It IS doing wonders for my shoulders, though. | I told her it was a surprise. Surprise! | Forty years married, and she still lets me plan the holidays.
SCORCH guitar Blitzle,Minun | They told me my act needed more fire! | They'll want their money back! | I sang one high note and a rock fell on my drummer.
GEMMA rangerf Helioptile,Pineco | People slip near the pools. Show me you're steady! | Steady as stone! | I put a rope up last week. It didn't last.
DUNCAN gent Aipom,Fletchinder | I take my tea down here. No need for a kettle. | A steaming defeat! | Milk? No? It would have boiled anyway.
FARRAH acef Zorua,Murkrow | The way out is just behind me. I'm the last flame you'll have to pass! | Snuffed! | Take a big breath out there. It's all sweet and ashy.
BRONSON sailor Ducklett,Wailmer | I'm a sailor without a sea! The lava's all I've got! | Man overboard! Not really! Please, no! | The ferry captain wouldn't let me sail it.
""",
"ROUTE_205": """
MARISOL=SUE&MAX sibs Mantyke,Remoraid | The tide washed us here! Or maybe we walked. | Washed away again! | We dig holes and the sea fills them. We're a good team. | My sister's the strong one! I'm the loud one! | I'M STILL THE LOUD ONE!
CAPER young Skrelp,Gumshoos | Last one to the palm tree is a rotten EXEGGCUTE! | That's me… | EXEGGCUTE heard that. It's not speaking to me.
SANTO guitar Charjabug,Plusle | Beach party! One song, one battle, no shoes! | The party's over! | DRIFTWOOD CITY lets me play by the canal. As long as I play quietly.
CORDELIA parasol Jigglypuff,Seel | I walk this beach at noon, when nobody else dares. | You dared! | JIGGLYPUFF sang, and the gulls fell asleep. It's lovely.
BUOY sailor Pyukumuku,Dewott | I've sailed around the lagoon a hundred times. It's a small lagoon! | Blown off course! | Still, a hundred times!
WAVERLY swimf Barboach,Finneon | The lagoon's so clear I can see my toes! And your next move! | I only saw my toes! | There's nothing hiding in here but me.
ANCHOR swimm Remoraid,Tirtouga | I float! I don't sink! Ignore the name! | Glug! | My parents had plans for me. Boat plans.
""",
"ROUTE_206": """
STONE hiker Cubone,Aron,Glimmet | There's a tunnel through these cliffs. I dug the first inch! | An inch away from winning! | Someone else dug the rest. But who STARTED it?
LEDGER kidm Solosis,Bronzor,Skarmory | I'm counting the steps! Four hundred and… you made me lose count! | Four hundred and lost! | One. Two. Three. It's fine. I have all day.
HARRIET runf Drilbur,Drifloon,Greedent | I run these stairs before breakfast! | I need breakfast… | It's nearly dinner. I live a long way down.
BOULDEN belt Throh,Sawk | I'm holding this cliff up! Don't distract me! | It stayed up! | Between you and me, I think it does that by itself.
TERRA rangerf Anorith,Farfetchd,Quilladin | Rocks fall here now and then. Are you quick on your feet? | Quicker than the rocks! | ECHO TUNNEL is the safe way. Loud, but safe.
MONTY camper Ariados,Stantler | I pitched my tent on a slope and slid all the way here! | Still sliding! | I'll try again higher up. For the view.
CLAIRE=PIA&TIA twins Plusle,Minun | The wind up here did our hair. What do you think? | Blown away! | It took the wind three hours. Don't touch it. | I'm the plus! She's the minus! | Together we make zero. That's how many battles we won today.
""",
"ECHO_TUNNEL_1F": """
HOLLIS hiker Omanyte,Lunatone | HELLO! …hello… Sorry! I always do that at the door! | GOODBYE! …goodbye… | It answers every time. It's very good company.
CORA picnic Steenee,Magnemite,Togedemaru | My lunchbox echoes. That means it's empty. | Empty-handed, too! | Echo, echo… sandwich, sandwich… It didn't work.
DIGBY ruin Rhyhorn,Palpitoad,Metang | The old folk scratched pictures in here! I think this one's a DUCK! | It's ducking you! | It might be a map. A map of a duck.
SHOUTY young Loudred,Clodsire | MY WHISMUR EVOLVED! WE'RE BOTH VERY LOUD! | WE LOST! | THANK YOU FOR THE BATTLE! …battle… battle…
BASALT belt Gurdurr,Machoke,Hitmontop | I carry one stone out every day. In a thousand years, no mountain! | You carried ME out! | Day four! Can't you tell?
TILLY lass Clefairy,Buneary | The CLEFAIRY dance here when nobody's watching. I'm nobody! | They stopped dancing! | Left, right, twirl. I'm learning.
QUARRY hiker Naclstack,Kabuto,Onix | See this ONIX? It IS the tunnel! Well, it made half of it! | It curled up! | It sneezed once. That's how we got the side passage.
ABACUS kidm Mawile,Pincurchin,Zangoose | If an echo takes two seconds, how big is the cave? Hurry! | Big enough to lose in! | The answer's “bring a lamp”.
MINA battle Primeape,Hitmonlee,Breloom | I practice my shouts in here! KIAI! | …kiai… | The echo sounded less sure than I did.
VICTOR gent Salandit,Girafarig | I once dropped a coin in here. I'm still listening for it to land. | There! …No, that was me. | Ping! Did you hear that? No?
LUCAN collector Gulpin,Unown,Quagsire | I've found an E and an O. I'm after a C and an H! | OH… | They spell OE. It's a start.
NADINE psyf Hatenna,Woobat,Elgyem | I heard your thoughts from the entrance. They echo. | You thought louder! | You were thinking about lunch. Everyone in here does.
GUS fisher Mantyke,Quaxwell | An underground stream, they said! Bring your rod, they said! | They said a lot of things! | It's dripping. I've caught four drips.
SILAS acem Growlithe,Amaura,Gabite,Gligar | The echo tells me who's coming. You sounded strong. | I heard right. | Down the ladder, across, and up again. Mind your head.
""",
"ECHO_TUNNEL_B1F": """
CRYSTAL beauty Psyduck,Crocalor,Solrock | Blue crystals everywhere! They bring out my eyes! | Shattered! | Take a picture. Of me. The crystals can be in it.
TOLLIVER ruin Pupitar,Misdreavus | Every crystal down here has a tone. Ting! | Tonk. | This one's a B flat. Don't lick it.
SPELUNKA picnic Kecleon,Maractus | I'm the best cave explorer in my whole class! There are four of us! | Best of four. Not of five. | The other three are upstairs. They're scared of ladders.
HARMON guitar Emolga,Rotom | One chord down here lasts a whole minute! | That was the longest minute of my life! | Don't clap! Please! It never stops!
GARNET lady Tangela,Swellow,Eldegoss | I asked for one sapphire. Father bought the cave. | Then I'd like to return it. | He didn't really. But he asked the price.
OTTO hiker Roggenrola,Roggenrola,Sudowoodo | ROGGENROLA hear everything! They ARE ears! | They heard you coming and still lost! | Whisper something nice to them. They like that.
TESSA battle Combusken,Pignite,Hitmonchan | I meditate by the crystals, and then I kick things! | Kicked out! | Breathe in. Breathe out. High kick.
ARCHIBALD expertm Shieldon,Perrserker | I helped carve the ladders! Backwards! On a bet! | You bet well! | They hold. Mostly. Hold on tight.
MOLE maniac Kricketune,Illumise,Lokix | The best bugs live where it's dark! | You brought too much light! | My lamp's off so I don't wake them. I've walked into you twice.
DOREEN fanf Igglybuff,Raticate | IGGLYBUFF bounces, and the echo bounces after it! | Boing… | Boing… boing… It's been an hour. Boing…
FELIX kidm Tadbulb,Kadabra,Chimecho | I brought my own lights! They bite! | Lights out! | TADBULB blinks when it's happy. It's the only lamp I need.
KESTREL bird Noibat,Swoobat,Tropius | My birds hate caves, so I brought bats! | They hung up on me! | They say the way up is on the far side. In squeaks.
AMOS ruin Cufant,Sudowoodo,Klawf | That tree's been here longer than the tunnel! …It moved! | It ran! | A tree. Underground. I should have asked questions.
RHEA acef Joltik,Mightyena,Dedenne | The mountain's older than all of us. Show it some respect, and me some battling! | Respect. | Climb the ladder when you hear the wind. That's daylight.
""",
"ECHO_TUNNEL_2F": """
PORTER hiker Krokorok,Diggersby,Sandslash | Fresh air! Smell that? It's coming from somewhere! | Out of breath! | I've been sniffing for the exit since noon.
WINNIE picnic Helioptile,Munchlax,Audino | HELIOPTILE unfolds when the sun's near. Look, one ear's up! | Both ears down! | Follow the ear! That's what I'm doing!
CHAZ guitar Loudred,Lanturn,Magneton | Two amps! Zero neighbors! | Unplugged! | STONEHAVEN asked me to rehearse in here. They asked very quickly.
DELPHI psyf Jynx,Girafarig,Mr Mime | I dreamed of you. You were taller. | I woke up. | In the dream you turned left. I'd go right.
GROVER belt Pancham,Scraggy,Machoke | I ran out of rocks to lift, so I'm lifting my POKéMON! | They're heavier than they look! | MACHOKE lifts me, I lift MACHOKE. Nobody's sure how.
MAVIS=MAY&ABE oldies Purugly,Grumpig | In our day we had no ladders. We had cousins with strong shoulders. | Our shoulders aren't what they were. | Say hello to my cousin on the way out. He's the ladder. | We've been in here since our honeymoon. We like the quiet. | …quiet… quiet… Lovely, isn't it?
DUSTY ruin Tinkatuff,Marowak,Forretress | One more dig and I'm retiring! I've said that eleven times! | Twelve! | Oh look, a pebble! One more dig!
TREVOR young Stunky,Ivysaur | My cave name is Shadow Fang! | My real name's TREVOR… | Can you call me Shadow Fang anyway? Just once?
ISADORA lady Grotle,Carnivine | I'm on a walking holiday. Nobody mentioned the walls. | Nobody mentioned you, either. | STONEHAVEN has a proper inn. Please say it has an inn.
BECK runm Corvisquire,Butterfree | Ladders are just stairs for people in a hurry! | You were in a bigger hurry! | Down two, up three. Best training there is.
PERCIVAL gent Bronzor,Braixen | I polish my BRONZOR with cave dew. Observe the shine! | I saw my own defeat in it. | You have something on your cheek, by the way. I saw that, too.
TAMSIN rangerf Skorupi,Floragato,Volbeat | I bring lost people out of here. You look like you know the way! | You do know the way! | Someone's always lost in here. Usually it's DIGBY.
CROFT acem Grimer,Magby,Frogadier,Ponyta | One last wall before STONEHAVEN! That's me! | You walked through it. | LEADER GARROW likes that sort of thing.
JOSIAH hiker Dugtrio,Lairon | Hold it! Which way did you come from? I need to go there! | Backwards it is! | Down, across, up. No. Up, across, down. I had it a minute ago!
""",
"ROUTE_207": """
MIDGE bug Shuppet,Ledian,Durant | My bug net caught a ghost! It went straight through! | The ghost got me! | It keeps coming back into the net. I think it likes it.
TATTER hex Sableye,Haunter,Houndstone | You look warm. May I stand near you? Hee hee! | Ice cold! | I'm only teasing. Mostly.
FENWICK camper Togetic,Vigoroth,Tauros | Whoever goes into GLOOMWOOD at night comes out in the morning! Spooky! | It IS spooky! | It takes about that long to get through.
LUCY lass Morgrem,Bouffalant | I'm not scared! You're scared! | Fine, I'm scared! | Will you walk behind me? Not too close. Not too far!
BARROW ruin Klefki,Runerigus,Spiritomb | An old road runs under these trees. It has lanterns and everything! | Who turned out the lights? | The lanterns used to burn all night. Now there's nobody to ask.
SABLE psyf Veluza,Sigilyph | I see a dark wood in your future. It's right there. | I didn't see THAT. | You'll meet someone in a tall hat. That's not a vision. I just saw them go in.
MURK bird Murkrow,Cramorant,Bombirdier | MURKROW picks up anything shiny. Mind your buttons! | It dropped everything! | Is this your button? No? Then whose is it?
""",
"GLOOMWOOD_EDGE": """
HOBBS camper Phantump,Kangaskhan | I pitched my tent by a nice stump. The stump moved! | It was a PHANTUMP! | It's asleep in my sleeping bag. I'll stand.
GRUNT gloamm Qwilfish,Arbok | Halt! TEAM GLOAM turned off these lanterns, and they're staying off! | You're glowing! Stop it! | It's a big wood. We had to climb a lot of ladders.
LAMBERT kidm Tadbulb,Gothorita,Bruxish | My night-light ran out! Is that a battle? Does it glow? | Dark again! | TADBULB, blink twice if you see the path.
PRUDENCE hex Sandygast,Rotom,Froslass | I've lived here all my life. Who are all these new people in hats? | Even you beat me! | The mist was never this thick when the lanterns burned.
GRUNT gloamf Thievul,Absol | You there! Do I look scary in this mist? | You didn't have to answer! | I practiced my laugh all morning. Mwa… ha? No?
BIRCHAM ruin Nosepass,Relicanth | My NOSEPASS says north is that way. The trees say it isn't! | I should have asked the trees! | When a tree and a compass disagree, leave.
ODETTE picnic Weepinbell,Dartrix,Oranguru | I only came to pick mushrooms! | I picked the wrong day. | Don't eat the ones that hum.
GRUNT gloamm Maschiff,Seviper | SELWYN says the dark is kind. It's certainly quiet! | You ruined the quiet! | My GRIMER doesn't mind the dark. It's never been this happy.
CASPER psym Rabsca,Malamar,Hypno | There's someone behind you. …There's always someone behind you. | It was me! | Don't turn around. It's shy.
GRUNT=GRUNTS gloamduo Shuppet,Nickit | We walk softly, we wear black and we never, ever trip over roots! | Oof! | That wasn't a root. That was a PHANTUMP. I said sorry. | Tiptoe, tiptoe! That's the TEAM GLOAM way! | They fell on me. Twice.
MERCY fanf Pumpkaboo,Dachsbun,Drampa | PUMPKABOO light up at night, dear. Better than any lantern! | Blown out! | I've got three on my porch and one in the pantry.
WALDO collector Unown,Stunfisk | I came here to look for UNOWN. Now nobody can find ME! | You found me! | I'm behind the tree. No, the other tree.
GRUNT gloamm Nidorino,Sneasel | Nobody passes! The path's a secret! Even I don't know it! | Then YOU tell me the way out! | Left at the crooked tree. They're ALL crooked!
HYACINTH aroma Lurantis,Comfey | Night flowers bloom here. TEAM GLOAM stepped on every one of them! | My poor petals… | They grow back. Good things do.
GRUNT gloamf Koffing,Nidorina | Pointed hats keep the mist off. It's not a fashion thing! | It's a little bit a fashion thing. | You get used to it. Doorways are the problem.
RAVEN acef Sealeo,Dragonair,Drednaw | I hunt people who bully POKéMON. Are you with the hats? | You're not one of them. Good. | There are more of them deeper in. Keep your team close.
""",
"GLOOMWOOD_DEPTHS": """
GRUNT gloamm Cacturne,Salazzle | Lost, little light? So are we! I mean, no, we're not! | We are! We're so lost! | I've been following that other grunt. He's been following me.
SPINDLE maniac Ariados,Vespiquen,Frosmoth | Webs all over the paths! Isn't it cozy? | You brushed right through! | Mind the big one. It has my hat.
GRUNT gloamf Sharpedo,Brambleghast,Scolipede | You're too bright! Turn yourself down! | Click. There I go. | How do you stay so cheerful in here?
OSWIN expertm Haunter,Orthworm | I've met every ghost in this wood. Lovely people. | See? You've made a friend. | They ask about you. “Who's the one with the lamp?”
TEMPEST guitar Raichu,Pawmot | I write sad songs. This place writes them for me! | Oh, that's a good last line. | It's called “Mist My Bus”. You'll cry.
GRUNT gloamm Dustox,Venomoth | Password! | That's not the password, but it worked. | It was “lamp”. We thought nobody would guess.
LOTTE lass Azumarill,Miltank | I promised my brother I'd find the lost lanterns! | Now who'll find me? | They're all still hanging there. They've just gone dark.
GRUNT gloamf Beedrill,Roselia,Crawdaunt | Shiny! My SABLEYE wants your badges! | It wants to go home! | It ate my flashlight. That's why I joined up, really.
GRIMWALD hex Honedge,Misdreavus,Runerigus | The mist tells me names. Yours is lovely. | It didn't tell me THAT. | It says goodbye. It says it slowly.
GRUNT=GRUNTS gloamduo Croagunk,Murkrow | We blew out two hundred lanterns! I did six! | You blew ME out! | I only have small lungs. | I did the other hundred and ninety-four! All by myself! | I'm still a little dizzy.
THADDEUS gent Sinistea,Heatmor | One simply must take tea at midnight. | The cup is cracked! | It's a ghost, you know. The tea. It's still quite good.
GRUNT gloamf Swalot,Grafaiai,Weezing | Dark woods, dark hats, dark thoughts! Boo! | You were supposed to jump! | I'm told I have a friendly face. It's a real problem.
ELSPETH picnic Tranquill,Lopunny,Staraptor | I've been here since the lanterns went out. I made a soup! | Soup's cold! | It's mushroom. Probably mushroom.
GRUNT gloamm Noibat,Golbat | My bats see everything! With their ears! | They didn't hear you coming. | They want hats, too. Do you know how hard it is to fit a bat?
WYATT rangerm Torkoal,Turtonator | A ranger never leaves a trail. That's why I can't find mine! | Lead the way, then! | If you light one lantern, I can find the rest.
GRUNT gloamf Gloom,Skuntank,Victreebel | ADMIN VESPER said one of you would come. She said to be brave! | I was brave for a while! | She's waiting by the town road. She isn't scared of anyone.
""",
"GLOOMWOOD_HEART": """
GRUNT gloamm Sneasel,Doublade | You came this far in the dark? Without a hat? | Hats off. | I took this job for the hat. I won't lie.
BRISTLE maniac Venomoth,Masquerain,Ribombee | Moths come for the light. No light, no moths! Those hats ruined my hobby! | Fluttered off! | Light one lantern, and they'll all be back. All nine hundred.
GRUNT gloamf Trubbish,Nidorino,Vullaby | This is the heart of the wood. It beats very slowly. Listen! | That was my own heart. | Thump, thump. It's still going pretty fast.
ALTHEA psyf Duosion,Espathra,Slowking | The trees dream here. I'm trying to read over their shoulder. | You woke them up! | They dream about light. Every single one.
GRUNT gloamm Malamar,Cofagrigus | My MUK put out a lantern by hugging it! | It hugged the ground! | It's a good hugger. It just doesn't let go.
JERICHO belt Falinks,Hariyama,Passimian | I train blindfolded! In here it makes no difference! | I didn't see that coming! | Is it off? Is the blindfold off? I honestly can't tell.
GRUNT gloamf Mightyena,Bombirdier | Boo! …Did that one work? | It never works! | The other grunts make me stand at the back.
ESMERELDA hex Spiritomb,Houndstone | My great-grandmother planted this tree. She's still in it. She says hello. | She likes you better than me! | She wants the lanterns back on. She was reading.
GRUNT gloamm Clodsire,Garbodor | We're nearly out of matches. I mean, we don't need matches! | Forget I said matches! | The one by the north gap has the last box.
LINUS young Phantump,Furret,Pelipper | I followed a PHANTUMP in, and now I live here! | It was a good life! | It shares its berries. It knows I'm lost. It's very kind about it.
GRUNT gloamf Grimer,Thievul | Admit it! It's prettier in the dark! | Everything looks better when you win. | Fine. I miss colors. I had a yellow scarf.
AUGUST expertf Hakamo O,Druddigon,Exeggutor | That's no palm tree, dear. That's my EXEGGUTOR. | It fell right over! | Three heads, and none of them brought a lamp.
GRUNT gloamm Morgrem,Seviper | Last warning! After me there's only one more warning! | That was the warning. | He's got the matches. You didn't hear it from me.
SILVANA beauty Poliwhirl,Seaking | Moonlight is so much kinder than sunlight. | And you're not kind at all! | Oh, you are. I can tell. It's the ghosts. They like you.
FABIAN dragon Swablu,Vibrava,Arctibax,Flapple | My dragons fear nothing! Except this place! | They're hiding behind me! | They'd like to leave. So would I. After you.
OPHELIA acef Vanillish,Alomomola,Stonjourner,Kingler | You can feel the wind from the north gap. Someone's standing in it, though. | A light in the dark. That's you. | One lantern lights the next. That's how it always worked in here.
""",
"ROUTE_208": """
LILAC aroma Dolliv,Parasect,Jumpluff | Every hedge has a secret. Mine is that I'm lost in them! | Pruned! | I planted this hedge, too. It got away from me.
QUENTIN gent Dodrio,Galvantula,Ambipom | A stroll, a flower and a fair fight. | Two out of three. | One does feel better for it. Good day!
ROSETTA=ROSE&JO couple Roselia,Cherrim | We match our POKéMON to the blossoms! | You clash! | Next spring we're all wearing yellow. | She picked my hat, my shirt and my POKéMON! | I do look good in pink, though.
JULES kidm Klang,Electabuzz,Kilowattrel | I'm cutting class! It's a gardening class! | Cut down! | The teacher's behind that hedge. Act natural.
ZINNIA beauty Medicham,Seadra,Lumineon | Smile! LUMEN CITY can see you from here! | I blinked! | You can't see one star over the city. Only lamps.
VAUGHN bird Pidgeotto,Fearow,Noctowl | They built their nests in a perfect row, just like the hedges! | Scattered! | Even the birds are tidy here.
HESTER fanf Persian,Electrode,Dubwool | Have you seen people in tall hats? They walked right over the tulips! | Well, you mind your step, at least. | They went into the old lamp store. Nobody's bought a lamp there in years.
""",
"GLOAM_HIDEOUT_B1F": """
GRUNT gloamm Dusclops,Toxicroak,Toxapex | This is a lamp store! We sell no lamps! Goodbye! | You didn't even buy anything! | It's hard to hide under a sign that says LAMPS.
GRUNT gloamf Banette,Absol,Nidoqueen | Who left the door open? You're letting the light in! | You're letting the light win! | We take turns on door duty. It's always my turn.
GRUNT gloamm Qwilfish,Lokix,Mabosstiff | My POOCHYENA can smell a flashlight a mile away! | It can smell trouble now! | It's got a cold. Damp basement.
GRUNT gloamf Amoonguss,Drifblim,Drapion | One intruder! I count one! Do I get a prize? | I'm out for the count. | Last month's prize was a candle. We weren't allowed to light it.
GRUNT gloamm Drowzee,Jellicent,Houndoom | The mind reader keeps finishing my sentences! | “I lost.” He said that, too! | He's in the deepest room. He told me you'd ask.
GRUNT=GRUNTS gloamduo Skuntank,Liepard | Down here it's always bedtime! | Nighty night! | We've got forty beds and one blanket. | Hush! Some of us are on the night shift! | It's always the night shift.
GRUNT gloamm Mismagius,Muk,Honchkrow | I guard the ladder! Nobody asked who guards ME! | I could have used a guard. | It's drafty by the ladder. I've asked for a scarf.
""",
"GLOAM_HIDEOUT_B2F": """
GRUNT gloamf Liepard,Froslass,Nidoking | Shh! ADMIN CORVIN is working, and he hates noise! | That was very loud! | He can hear you breathe from two floors away.
GRUNT gloamm Arbok,Dusclops,Gengar | We moved the machine down here ourselves! My back! | My back again! | It hums all night. He says it's thinking.
GRUNT gloamf Swalot,Brambleghast,Houndoom | We used to be nobody. Now we're nobody with matching hats! | It's a nice hat, though. | My old job was selling ice cream. I think about it a lot.
GRUNT gloamm Grafaiai,Drifblim,Nidoqueen | When the lights go out for good, nobody will see me lose! | You saw that? | It's dark. I can say it slipped.
GRUNT gloamf Dustox,Banette,Weezing | SELWYN promised us stars! Real ones! When did you last see one? | I'm seeing some now! | You can't, not from LUMEN CITY. He isn't wrong about that.
GRUNT gloamm Trevenant,Salazzle,Toxapex | You're one floor from the ADMIN! He'll switch you off! | Switched off! | Between us? He frightens me. He never blinks.
GRUNT gloamf Beedrill,Sharpedo,Hypno | Mind reader, tell me! Will I win this one? …He said no! | He was right! | I asked if I'd ever be happy. He said “ice cream”.
""",
"LUMEN_TOWER_2F": """
CLERKLEY kidm Klink,Xatu,Toucannon | This is the second floor: numbers! We count things! | Minus one! | I count staplers. There are nineteen. There were twenty.
DEXTER psym Hattrem,Grumpig,Musharna | I type with my mind. It's faster. And louder. | Error! | My coffee floats, too. HR has asked me to stop.
MINERVA acef Charmeleon,Wugtrio,Granbull,Camerupt | My meeting's in two minutes. That's plenty! | I'll be early, then. | It could have been a letter.
BARTLEBY gent Shiinotic,Manectric,Carbink | I would prefer not to. …Oh, very well! | I would have preferred to win. | The stairs are over there. I'd prefer not to.
PENNY lass Grovyle,Purugly,Cyclizar | It's bring-your-daughter-to-work day! And my POKéMON! | Dad! I lost! | I'm the boss of this desk. I made a sign.
""",
"LUMEN_TOWER_3F": """
LORRAINE=LORI&BEN couple Persian,Delcatty | Third floor: gifts, hats and heartbreak! | Heartbreak it is! | Try the hats. Everybody tries the hats. | Quick, battle us, before she finds another hat! | She found another hat.
BASKET fanm Dewgong,Miltank,Arctozolt | I carry the bags. I've been carrying them since spring! | Dropped them all! | She's in the changing room. She went in last week.
GIDEON rich Fraxure,Chansey,Dracozolt | I'll take one of everything! Including your badges! | Not for sale, then. | Can I at least buy the shelf?
FIFI beauty Araquanid,Octillery,Beartic | One spray of this, and you'll forget your name! | What was I doing? | It's called “Evening Tide”. It smells like SLOWPOKE.
MORTIMER expertm Crabominable,Grapploct,Flamigo | I came up to use the bathroom. That was in March. | I'll sit down, then. | They have a chair department! It's all I need.
""",
"LUMEN_TOWER_4F": """
VIOLETTA acef Kirlia,Wartortle,Ninjask,Shuckle | Fourth floor: battle fashion! It's what you wear AND how you win! | Out of season! | Green is in this year. Ask my KIRLIA.
SPARK young Magnemite,Crustle,Scyther | I fix the lights up here! With my POKéMON! Don't tell them! | Blown a fuse! | It's cheaper than an electrician, and it purrs.
HUGO sailor Barbaracle,Arctovish,Dracovish | I can see my ship from up here! She's leaving! | She left! | It's fine. She comes back Tuesday.
JOSETTE breederf Happiny,Pinsir,Heracross | I'm shopping for baby POKéMON! Very small hats! | Too cute to win! | HAPPINY carries a stone and calls it an egg. I don't correct her.
CLIVE collector Piloswine,Swanna,Hawlucha | I collect elevator buttons. The lift's out. Want to see? | You pushed my buttons! | That's a 7. That's a 12. That one's a doorbell.
""",
"LUMEN_TOWER_5F": """
GALILEA psyf Alakazam,Claydol,Orbeetle | We used to watch the stars from here. Now we watch the lamps. | A shooting star! | If the city went dark for just one night, you'd see all of them.
COSMO kidm Zebstrika,Copperajah,Ursaring | I know every star by name! I've seen three! | That makes four! | I'll see the rest one day. I've got a list.
VANCE gent Eelektrik,Magmar,Talonflame | From this window I can see everyone in LUMEN CITY. You walk very fast. | And battle faster! | You stopped to look at the fountain. Everyone does.
ADELE acef Lampent,Cradily,Kabutops,Kleavor | A battle at the top of the city! Don't look down! | Down I went! | You can see DUSKMOOR's lighthouse from here. It's been dark for a long time.
ORBIT maniac Venomoth,Armaldo,Vikavolt | Moths fly up here for the lights! All five floors! | Drawn to defeat! | They get tired and take the stairs back. I've seen it.
""",
"ROUTE_209": """
BLIZZ young Mantine,Bewear,Stoutland | Snowball fight! …I forgot to bring snow! It's right there! | Cold feet! | I made a snow TRAINER. It beat me, too.
EDELINE picnic Ferrothorn,Boltund,Abomasnow | The air's thin up here. So's my patience! Battle! | Out of air! | Breathe slowly. Look at the sea. Better?
BJORN hiker Carracosta,Omastar,Donphan | I've climbed this mountain in every weather! Today's is “more”! | Snowed under! | Yesterday's was “sideways”.
CARDIGAN fanf Cetoddle,Unfezant,Oranguru | I knit sweaters for POKéMON! This one's a size CETODDLE! | You've dropped my stitches! | It doesn't need one. It just likes the pocket.
FALCON bird Tropius,Skarmory,Corviknight | Nothing flies higher than us! | Nothing falls farther, either. | SKARMORY hums in the cold. It's the feathers.
TUNDRA runf Whiscash,Rhydon,Mudsdale | I'm racing the snow to the top! | The snow won! | It always does. I'll catch it on the way down.
IGOR belt Hariyama,Flamigo,Conkeldurr | I bathe in the snow! It makes me strong! And blue! | B-b-beaten! | I can't f-feel my t-toes. That's how you know it's w-working.
""",
"FROSTVEIN_CAVE_1F": """
NORA picnic Lilligant,Kangaskhan,Simisage | Slippery! Slippery! Slippery! …Oh, hello! | I slipped! | Once you're on the ice, you're going all the way across. Wheee!
GRUNT gloamm Lampent,Palossand,Toxicroak | My GRIMER froze to the floor! Come back later! | It's stuck AND beaten! | I'm chipping it out. It thinks this is a game.
YVES gent Togedemaru,Simisear,Rapidash | I came for the ice. It's an excellent year. | A chilled defeat. | A single cube in a glass, and you can taste the mountain.
SVEN hiker Cetoddle,Rampardos,Garganacl | CETODDLE eats ice! We've been digging for a week! It's been eating for a week! | We're full. | We're halfway to the other side. One bite at a time.
GRUNT gloamf Amoonguss,Jellicent,Drapion | They said “wear a hat”. They didn't say “wear boots”! | My toes! | ADMIN CORVIN isn't even cold. I don't think he noticed.
PEARL=NEL&PEL twins Lunatone,Solrock | Our reflection's in the wall! There are eighteen of us! | Eighteen of us lost! | Hi! Hi! Hi! They're all very friendly. | Which one of us is real? Guess! Quick! | I'm not sure anymore, either.
OLAF belt Throh,Passimian,Hawlucha | I can stand on one leg on ice! Look! LOOK! | Did you see it? Before I fell? | Two seconds! A record!
GRUNT gloamm Crawdaunt,Skuntank,Golurk | HOUNDOOM keeps us warm. That's an order! Sort of! | Fire's out! | We huddle. Nobody talks about it.
FREYA battle Sawk,Falinks,Heracross | A calm mind doesn't feel the cold. Mine is VERY calm! | It's f-f-fine! | I'm c-c-calm. So c-c-calm.
TOBIAS ruin Bastiodon,Bronzong,Scizor | Something's frozen in the wall! It's me! It's a mirror! | It's still me! | It's been a confusing morning.
GRUNT gloamf Golurk,Scolipede,Revavroom | We're digging out something shiny for SELWYN! Oh, I wasn't supposed to say! | I wasn't supposed to lose, either! | It glows like a night-light. I'd like one for my room.
SOLVEIG aroma Mawile,Lilligant,Scovillain | A flower that blooms on ice. Isn't she brave? | The frost got her! | She'll open again by morning. She always does.
JONAS fisher Dewgong,Barraskewda,Floatzel | I cut a hole in the ice, and there's more ice! | There's more of YOU! | I'm nine feet down. The fish are laughing at me.
BRITTA rangerf Kricketune,Chatot,Carnivine | Don't run on the ice. People slide into me all day long! | You slid right past me! | Down the ladder it gets colder. Button up!
""",
"FROSTVEIN_CAVE_B1F": """
GRUNT gloamm Roselia,Cacturne,Mabosstiff | Freeze! …Get it? Because of the ice? | Nobody laughs in this team. | I've got more! What did the ice say to the… no? Okay.
LARS guitar Minun,Stunfisk,Arctozolt | Ice guitar! Three songs, and then it melts! | One song! | The solo dripped on my shoes.
INGA lady Spinda,Gumshoos,Kecleon | The palace of ice! I've been queen here for an hour! | I give up my crown. | It was made of ice. It's in my hair now.
GRUNT gloamf Nidorina,Gloom,Doublade | SABLEYE keeps licking the glowing ice! Its tongue is stuck! | It let go! Thank you! | It's stuck again.
EINAR dragon Dratini,Sliggoo,Appletun,Druddigon | Dragons can't stand the cold. That's exactly why we train here! | Can't stand at all! | DRATINI's in my jacket. It's not coming out.
SNORRI hiker Onix,Gabite,Lunatone | This ice is older than people! Don't tell it about people! | It heard! | It cracked. I think it's upset.
GRUNT gloamm Palossand,Scrafty,Victreebel | No entry! TEAM GLOAM is thawing something! | We're thawing slowly. | We only have one hair dryer. And no plug.
FINLEY young Cetoddle,Cetoddle,Obstagoon | Two CETODDLE! They skate! I fall! | We all fell! | Hold their fins and don't let go. That's the secret.
HILDA expertf Gothitelle,Sneasler,Lapras | My LAPRAS has carried me across every bay in LUMARA. | Not this one, it seems. | She hums when she's happy. Hear that? She doesn't mind losing to you.
GRUNT gloamf Shiftry,Pangoro,Overqwil | You're from GLOOMWOOD! You lit the lanterns! I'd just got used to the dark! | Now I'm used to losing. | The mist lifted, and I saw the stars. Don't tell anyone I liked it.
MIKKEL runm Plusle,Vespiquen,Aerodactyl | Ice sprints! You don't stop until you hit something! | I hit something! | It was the wall. It's always the wall.
EIRA psyf Beheeyem,Reuniclus,Mr Rime | The ice remembers the night the star fell. It's still a little bit warm in the middle. | You're warm all the way through. | Put your ear on the wall. That's not water. It's singing.
GRUNT gloamm Muk,Nidoking,Cursola | They told me the ice was starlight. I licked it. It's just ice. | Just ice… | …It did taste a bit like summer.
SOREN acem Golduck,Clawitzer,Wailord,Dhelmise | Down here, only the light in the ice shows you the way. | And you follow it well. | One more ladder down. A quiet man in a tall hat went that way. He didn't blink.
""",
"FROSTVEIN_CAVE_B2F": """
GRUNT gloamf Garbodor,Honchkrow,Glimmora | ADMIN CORVIN said “no noise”. Can we battle in a whisper? | (I lost!) | (Good battle!) (Mind the ice!)
ASTRID acef Glalie,Politoed,Avalugg,Cloyster | Cold as ice, hard as a shell. Come and try! | You found the pearl. | It won't open for just anyone.
GRUNT gloamm Vullaby,Mismagius,Tentacruel | I carried that ice all morning! It's melting in my pocket! | My pocket's wet! | Did he say to keep it cold? He DID say to keep it cold.
KASPAR ruin Quagsire,Lunatone,Coalossal | A star broke right here, and its light ran into the ice! I can prove it! | You broke my proof! | It only glows when somebody nearby is happy. I wrote that down.
GRUNT gloamf Ariados,Seviper,Venusaur | One more job, and then it's dark forever! And then… what do we do then? | I never thought that far. | Maybe I could open an ice cream shop. In the dark?
RAGNA battle Hakamo O,Machamp,Sirfetchd | I punch icicles before they land! | One landed. | It's good for the reflexes. And for the ears. Ting!
GRUNT=GRUNTS gloamduo Houndoom,Drapion | We're the last guards! It's just us and ADMIN CORVIN from here! | Now it's just him! | He told us to go home. He didn't even look up. | If we lose, we get to go home! I mean, we won't lose! | My mom made soup. Let's go.
VALDIS dragon Drampa,Turtonator,Flygon,Tyrantrum | A dragon sleeps in every glacier. I woke mine for you! | Back to sleep. | LEADER TAVIA taught me to be patient. It took ages.
TORSTEN hiker Gliscor,Toedscruel,Aurorus | Three floors of ice, and you're not even shivering! | I'm shaking, though! | SKYREACH is just above us. You can smell the cocoa.
LUMI lass Tsareena,Lickilicky,Sylveon | The ice glows when I giggle! Watch! Hee hee! | It's glowing at YOU! | It's glowing so much! It must like you!
MAGNA expertm Excadrill,Lucario,Wyrdeer | I came here to be alone with my thoughts. I only have four. | That's a fifth: I lost. | One of them's a song. The other three are soup.
GERDA fanf Pyroar,Porygon2,Luxray | I bring blankets for the wild ones. Who are these people with the hats, dear? | You're quite warm, dear. | I gave the hats a blanket, too. They looked so cold.
IVAR swimm Huntail,Seismitoad,Starmie | The water under the ice is perfect! Come in! | I'll get out, then. | No? Nobody ever comes in.
SIGRID acem Cryogonal,Torterra,Meganium,Centiskorch | One more turn, and you're out in the snow. If the quiet one lets you. | He'll have to. | I tried to pass him. He looked at me, and I forgot why.
""",
"ROUTE_210": """
AURELIA acef Ampharos,Sandaconda,Yanmega,Hippowdon | Everyone on this road has eight badges. Everyone wants one more thing. | I want a rest. | The LEAGUE has five doors. They only open one way.
MAXIMUS=MAX&BEA couple Hariyama,Medicham | We trained for ten years to stand on this road! | Ten more… | It's a good road. I don't mind staying. | He lifts the rocks. I tell them where to go. | Ten years, and he still can't fold a towel.
BELLONA battle Grapploct,Bewear,Sneasler | No stairs, no wind, no luck! Only skill! | It was skill, all right. | I'll be waiting for the rematch. Bring snacks.
CONRAD expertm Slowbro,Steelix,Farigiraf | Calm hands win battles, child. Look at mine. | They're shaking! | It's the wind. It's always the wind.
SERAPHINA dragon Shelgon,Altaria,Cyclizar,Dracovish | My dragon sings before every battle. Listen well! | The song's over. | She's still humming. It's your tune now.
LEOPOLD gent Tinkaton,Arboliva,Jolteon | I knew CALDER when he was just a boy with a lamp and a big smile. | He'll enjoy meeting you. | He hasn't changed. The lamp got bigger.
TALIA rangerf Illumise,Eldegoss,Krookodile | The last ranger on the last road! Show me what the islands taught you! | They taught you well. | Think of everyone you met on the way. They're all cheering.
""",
"LUMARA_SHRINE": """
GRUNT gloamf Weavile,Grimmsnarl,Dusknoir | The torches went out on their own! Isn't that great? …Isn't it? | I don't like it here. | I want to go home. Is it still light at home?
GRUNT gloamm Cursola,Dhelmise,Obstagoon | We won't let you wake it! Wait, no! We won't let you STOP us waking it! | I'm all mixed up! | Something down there breathed in, and my lamp went out.
GRUNT gloamf Roserade,Ceruledge,Umbreon | ADMIN VESPER hasn't said a word for an hour. She's just staring at the dark. | You brought the light back… | Go on. Somebody should talk to her.
""",
"CORALPORT_CITY_GYM": """
VOLTA lass Toxel | One little shock, and you'll dance all the way out! | I'm the one dancing! | LEADER MARLO says I'm a bright spark!
AMPERE kidm Pichu,Shinx | A GYM trainer's job is to wear you down! | Worn out! | My battery's flat. Tell LEADER MARLO I tried!
RIFF guitar Pawmi | You have to get past the band first! | We're off the stage! | LEADER MARLO's on lead guitar. We just carry the cables.
""",
"MOSSGROVE_TOWN_GYM": """
FROND aroma Sunkern,Cherubi | Mind the branches! And mind my SUNKERN! | Snapped! | We water the GYM twice a day. Bring boots.
THICKET rangerm Snivy,Grookey | LEADER FEN's upstairs in the leaves. You're down here with me! | Up you go! | She can hear you coming. The branches tell her.
PETAL lass Fomantis,Sprigatito | I grew up in this GYM! In that flowerpot! | Uprooted! | I don't fit in it anymore. I've tried.
""",
"EMBERFALL_TOWN_GYM": """
FORGE kindler Litwick,Monferno | LEADER BRANN heats the floor. I heat up the challengers! | Cooled down! | You smell like smoke. That's how we say welcome.
STOKER hiker Darumaka,Torracat | I shovel the coal around here! | Shoveled aside! | Six buckets a day. LEADER BRANN likes it toasty.
FLARE lass Vulpix,Vulpix | Twelve tails! Count them! | They're all drooping! | They shed. In a GYM full of fire. It's a problem.
""",
"DRIFTWOOD_CITY_GYM": """
RIPTIDE swimm Krabby,Prinplup | The floor's slippery, and so am I! | Slipped up! | LEADER NERISSA never slips. She glides.
LAGUNA swimf Spheal,Goldeen | Listen! LEADER NERISSA's singing. You'll miss it if we battle! | I missed a note. | It's a new song. I think it's about you.
DEWEY tubem Binacle,Luvdisc | I'm the youngest one in the GYM! I get to hold the towels! | I dropped the towels! | They're all wet. Everything's wet here.
""",
"STONEHAVEN_TOWN_GYM": """
GRANITE belt Corsola,Klawf | Rule one: don't move. Rule two: see rule one! | I moved! | LEADER GARROW stood still for a week once. A bird moved in.
ROXIE battle Archen,Pupitar | You don't climb a mountain by looking at it! | You climbed right over me! | One step at a time. That's the whole secret.
COBB ruin Sudowoodo,Solrock,Relicanth | Some of these rocks are trees! Some of these trees are rocks! | I'm between a rock and you! | Water the ones that wiggle.
""",
"DUSKMOOR_TOWN_GYM": """
SHADE hex Frillish,Runerigus | Come closer. Closer! I can't see you! | There you are. | LEADER MORWEN keeps it dark so that everyone feels brave.
PHANTOM ninja Sableye,Cofagrigus | You didn't see me! I'm a shadow! | You saw me the whole time? | I practiced behind a curtain. My feet stuck out.
DUSK psym Spiritomb,Houndstone | In the dark, everybody's the same size. | You're bigger. | LEADER MORWEN will be pleased. She likes a bright visitor.
""",
"LUMEN_CITY_GYM": """
NOVA psyf Metang,Bruxish,Sigilyph | LEADER ORIN's back! He told us you'd come at exactly this minute! | He told us that, too. | He knew he'd be kidnapped, you know. He packed a lunch.
ZENITH psym Chimecho,Veluza,Espathra | I'll guess your next move! …Is it a move? | It was a move! | I'm right about half the time. It's a gift.
QUILL gent Rabsca,Xatu,Grumpig | These floors will send you round in circles, my friend. | Round and round I went! | Think where you'd like to be. Then go the other way.
""",
"SKYREACH_TOWN_GYM": """
WYVERN dragon Fraxure,Sliggoo,Dracozolt,Tyrantrum | No tricks, no walls! Just a long hall and dragons! | Grounded! | LEADER TAVIA says a straight road is the hardest one.
AERIE bird Dragonair,Arctibax,Dipplin | The wind blows right through this GYM! We like it! | Blown away! | Close the door on your way out. No, leave it open.
DRAKE dragon Dratini,Druddigon,Turtonator,Flygon | I've been hugging this DRATINI for three days! It worked! We're friends! | We're sad friends! | Dragons are shy. They just look fierce so nobody asks.
""",
"BLOSSOM_ISLE": """
MARINER swimm Panpour,Brionne | You don't get many people out here! Let's make the most of it! | That was the most of it! | The water smells of flowers here. It's nice, until you swallow some.
LILY swimf Skrelp,Croconaw | I swim here for the petals! They stick to my cap! | My cap came off! | I look like a cake. It's worth it.
DAISY aroma Bayleef,Maractus | THISTLE lets me pick one flower a day. I've been choosing since dawn. | You picked the right POKéMON. | The blue one. No. The yellow one. No…
BARLEY breederm Igglybuff,Delibird,Flaaffy | Fresh air, soft grass and no roads! It's perfect for little ones! | They want a nap now! | They found a sunny patch and stopped. So did I.
""",
"TIDEPOOL_CAY": """
SPLASH tubem Finizen,Marshtomp | Did you know that if you stand in a pool, you're a tide pool POKéMON? | I'm a tide pool loser. | A STARYU sat on my foot. We're neighbors now.
CURRENT swimm Alomomola,Drednaw | I'm swimming to WRECK REEF for treasure! | You're the treasure hunter! | I've found an anchor. I can't lift it. I can't leave it, either.
DRIFT swimf Pyukumuku,Quaxwell,Cramorant | I don't swim. I drift. | I drifted off. | One day I'll end up somewhere nice. Oh! I did!
""",
"TIDEPOOL_GROTTO": """
MARSH fisher Staryu,Frogadier | It's wet, it's dark and it's all mine! | It's all yours! | My umbrella's for the ceiling. It drips.
""",
"HOLLOW_ROCK": """
SURGE swimm Dewott,Drizzile | The tide pulls hard around here! Hold on to something! | I let go! | There's a rock behind you. Well, there's rock behind everybody.
TIDA swimf Wugtrio,Gorebyss | Hum along! Hmmmm! The rock starts it, I finish it! | Off-key! | It's a low note. You feel it in your teeth.
""",
"HOLLOW_ROCK_CAVE": """
CAVERN hiker Sandslash,Stonjourner | I came for one night. That was before I lost the door! | Show me the door! | It's behind you! It was behind you the whole time!
SHARD ruin Perrserker,Klefki,Durant | The miner says there's nothing here. That's what he WANTS us to think! | There's nothing here… | …Or IS there? No. There isn't.
""",
"WRECK_REEF": """
ABYSS swimm Clamperl,Palpitoad,Lanturn | It's deep on the far side. Something down there has a light! | It was my LANTURN. | It swims ahead of me at night. I've never once been lost.
MORAY swimf Lombre,Sealeo,Bibarel | I dive for spoons! The ship had hundreds of spoons! | You scooped me up! | Two hundred and six spoons. No forks. Isn't that strange?
""",
"WRECK_REEF_CABINS": """
STOWAWAY young Staravia,Frosmoth | I hid on this ship to see the world! It hasn't moved in years! | I've been found! | Nobody told me it was a wreck. The beds are comfy.
MADAME psyf Sinistea,Elgyem | Cabin twelve. I booked it for one night, some time ago. | Do ring for the steward. | The steward's a SINISTEA. The service is excellent.
""",
"STARFALL_ISLE": """
NEBULA swimf Seadra,Simipour,Arctovish | Float on your back and look up! Now battle! | I'm still looking up! | The stars don't wobble. That's you. That's the waves.
METEOR swimm Wailmer,Araquanid,Carracosta | I heard a star fell here! I dive for the pieces! | I fell, too! | This one's a bottle cap. This one's a shell. This one… is a bottle cap.
""",
"STARFALL_CRATER": """
LUNA psyf Gothorita,Kadabra,Medicham | Put your hand on the ground. It's still warm. | So are you. | STELLA says the star was lonely. Can stars be lonely?
ORION collector Metang,Clefable,Comfey | Metal from the sky! It walked up and joined me! | Back to earth! | It has four legs and no eyes, and it always knows the way home.
""",
}

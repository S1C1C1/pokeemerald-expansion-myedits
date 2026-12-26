"""Most of the trainers standing around Lumara. wilds.py finds each of them a place to stand.

One line per trainer, those nearest the entrance first: NAME kind Pokemon,Pokemon | before | beaten | after.
Kinds are listed in wilds.KINDS and levels per area in wilds.LEVELS. A " / " starts a new page of text.
New trainers go at the end of the last area, so that everybody keeps their number in old saves.
"""
AREAS = {
"ROUTE_201": """
PIP young Skitty | I got my first POKéMON yesterday! Let's see what it does! | It does losing! | I'm still proud of it. Look at that tail!
DOTTY lass Sunkern,Petilil | My garden followed me here! It wants to battle! | Oh, they wilted! | SUNKERN naps all day. I'm a little jealous.
JASPER bug Karrablast | Bugs are the best! I'll prove it in one battle! | One battle wasn't enough! | This pond is full of bug songs in the evening.
POSY picnic Lotad | My sandwiches fell in the pond, and LOTAD wears them as a hat now! | Hat's off to you! | The bread kept its shape. Well, for a while.
RUDY camper Seedot | I live in a tent now! Day one! Come at me! | Day one is going badly. | Mom can see my tent from the kitchen window.
""",
"ROUTE_202": """
CHIP young Shellder | A SHELLDER bit my finger, so I caught it! | Now it's biting me again! | It lets go if you say please.
SUNNY tubef Luvdisc,Staryu | The sea tickles! Bet your POKéMON are ticklish, too! | Hee hee! We lost! | I'm going to swim to the horizon one day. After my nap.
MARLIN swimm Staryu | I swim this beach end to end, ten times a day! | Make that nine! | CORALPORT's harbor is just past the trees.
CALLA parasol Cottonee,Petilil | Keep out of my shade, please. | Oh, now the sun's in my eyes. | A parasol, a breeze and a beach. What more is there?
BARNABY fisher Lotad,Wishiwashi | I've waited here since sunrise for a big one. Are you a big one? | You're a big one, all right! | WISHIWASHI gets a lot bigger when I'm not looking.
""",
"ROUTE_203": """
TWIGGY bug Seedot,Shelmet | I built a bug hotel! Five stars! Fight the guests! | They checked out! | SHELMET got the room with the view.
MAPLE picnic Skitty,Cottonee | Did you see WHISPERWOOD? The trees in there talk behind your back! | What did they say about you? | They said “shhh”. That's all they ever say.
BUD young Lotad,Lotad | Two LOTAD! One for each hand! | Now my hands are empty! | They take turns sitting on my head.
IVY aroma Petilil,Sunkern | Follow your nose! It led you to me! | Something smells like defeat. | The best flowers grow where nobody stepped.
LOGAN camper Exeggcute,Seedot | I've got firewood, matches and a grudge! | Just firewood, then. | I'm not allowed matches. I just said it to sound tough.
FAWN lass Skitty,Skitty | Which one's the cute one? Trick question! They both are! | They're cute even when they faint! | SKITTY chased its tail all the way out of the woods.
RUSSET fanm Minccino,Pikachu | My MINCCINO swept the whole path this morning! | And you swept us! | It won't stop. My house has never been cleaner.
""",
"WHISPERWOOD_SOUTH": """
CLOVER lass Cottonee,Petilil | Shh! The trees are whispering! …They say I'll win! | The trees fibbed! | Follow the sandy path, or don't. The woods don't mind.
BEETLE bug Karrablast,Karrablast | Karrablast! Karrablast! Say it with me! | Karra… lost. | They nap in a pile. It's the best thing in the world.
FERRIS camper Seedot,Lotad | I'm playing hide-and-seek with thirty friends. You found me first! | You found my weak spot, too! | I've been hiding since Monday. Do you think they went home?
JUNE picnic Sunkern,Skitty | Halt! This picnic blanket is my kingdom! | The queen has fallen! | You may have one grape. One.
BRAMBLE hiker Geodude,Seedot | Woods are just mountains with too much hair! | Close shave! | I prefer rocks. Rocks don't drop things on you.
MOTH bug Shelmet,Seedot | I'm looking for a bug nobody's ever seen! | I didn't see that coming, either! | If nobody's seen it, how will I know it's the one?
SAGE rangerf Petilil,Exeggcute | WHISPERWOOD is under my watch. Show me you'll be kind to it. | Kind and strong. Good. | Take only pictures. And that item over there, I suppose.
TOBY young Pikachu | I found a PIKACHU! I'm never putting it down! | Okay, I'll put it down for a bit. | My arms are tired. It ate a lot of berries.
WILLOW aroma Cottonee,Sunkern | Breathe in. That's moss, rain and a hint of battle. | And a hint of defeat. | The older the tree, the softer the whisper.
NICO kidm Unown | My homework is to count the trees. I lost count when you walked in! | One loss. I can count that. | One, two, three… was that one already a three?
PEPPER picnic Lotad,Skitty | I packed for three days and got lost in three minutes! | Packed up in three turns! | North is where the moss is. The moss is everywhere!
OAKLEY camper Seedot,Seedot | Acorns! Everywhere! They're all SEEDOT! | Cracked! | I sat on one. It was very polite about it.
LARK bird Hoothoot,Taillow | My birds know every branch in here! | They forgot to duck! | HOOTHOOT sleeps through the day. And through battles.
MYRTLE fanf Skitty,Igglybuff | Aren't they precious? No, really, answer me! | Still precious! | I knitted them all scarves. Out they go, in they come, scarves off.
REED fisher Lotad,Wishiwashi | A pond in the middle of the woods! Nobody else knows! …Except you! | Well, keep it quiet. | I threw back the little ones. They were all little ones.
TANSY lass Petilil,Skitty | You stepped on a twig! I heard it! The whole wood heard it! | I should have tiptoed. | The trees remember footsteps. Yours are nice and light.
GRUBB maniac Karrablast,Shelmet | I trade bugs. I trade stories about bugs. I trade bug jokes! | Bugged out! | What do you call a KARRABLAST in armor? Lucky!
ASPEN acem Nuzleaf,Skitty | The deeper woods are no place for beginners. Prove you aren't one! | No beginner at all. | The path ends up ahead. After that, trust your feet.
""",
"WHISPERWOOD_NORTH": """
JUNIPER rangerf Exeggcute,Seedot | No path from here on! Think you can manage? | You'll manage. | If you keep passing the same pond, that's because it's the same pond.
ROOT hiker Geodude,Geodude | I've been walking in circles for a week. My boots love it! | My legs gave out! | It's not lost if you like where you are.
DAPPLE lass Cottonee,Swirlix | Light through the leaves, and a battle under them! | A shadow fell over me! | I'm drawing a map. So far it's a very nice tree.
CRICKET bug Shelmet,Karrablast | Chirp chirp! That's bug for “battle”! | Chirp… That's bug for “ow”. | My sister speaks bird. Dinner at our place is loud.
THORNE belt Makuhita | I punch trees to train! The trees are winning! | And so are you! | I said sorry to every tree on the way back.
FIDDLE guitar Lotad,Nuzleaf | I came to the woods to write a song! Listen to verse one! | There's no verse two. | It rhymes “tree” with “tree”. I'm working on it.
OLIVE picnic Sunkern,Exeggcute | EXEGGCUTE looks like lunch, but don't you dare! | They scrambled! | We had a talk about it. Nobody gets eaten.
ACORN young Seedot,Nuzleaf | My name's ACORN! My POKéMON's an acorn! We're a team! | Nuts! | One day I'll be a tree. That's what Dad says.
FLORA aroma Petilil,Sunflora | LEADER FEN gave me this SUNFLORA as a bud! | It turned away from me! | LEADER FEN runs through here every morning. You can't keep up. Nobody can.
SPRIG kidm Pikachu,Seedot | My science project is lost in here. So am I. So is my teacher! | I'm losing everything today! | We decided this is the classroom now.
VERN expertm Lombre,Nuzleaf | Sixty years I've walked these woods. They've moved the exit twice! | You've walked right through me. | Head for the light between the trees. That's the exit. Or a pond.
MARIGOLD lady Swirlix,Spritzee | My shoes are ruined, my dress is ruined and I'm having a wonderful time! | Even better! A ruined battle! | I'm never going back to the garden parties.
HUCK camper Lotad,Karrablast | I built a raft! Then I found out it's a very small pond! | Sunk! | It floats. It doesn't go anywhere, but it floats.
LICHEN collector Shelmet,Unown | I collect moss. This is the good moss! | Moss dismissed. | Forty-one kinds! This one's called Gary.
PHOEBE picnic Skitty,Minccino | I left a trail of crumbs, and MINCCINO tidied them all up! | It tidied up my chances, too! | We live here now. It's very clean.
HAWK bird Taillow,Doduo | My birds could show you the way out. Beat them first! | Straight up! That's the way out for birds, anyway. | DODUO can't fly either. We're all walking.
WOODY rangerm Nuzleaf,Exeggcute | I've led nine lost hikers out today. You'd make ten! | You don't look lost at all. | MOSSGROVE TOWN is a short walk from the northern gap.
SYLVIE acef Lombre,Petilil | You're nearly out. The woods saved their best for last! | They saved it for you, it seems. | The trees went quiet when you won. That's how they clap.
""",
"ROUTE_204": """
ASHLEY picnic Vulpix,Capsakid | There's ash in my hair, ash in my shoes and ash in my lunch! | Dust to dust… | Mm. Smoky sandwich.
CLINKER ruin Geodude,Nosepass | This whole mountain used to be on fire! I'm sorry I missed it! | I'm the one who got burned. | CINDER CAVE runs right under us. You can feel it in your feet.
SPARKY young Tadbulb,Pikachu | Touch this rock! It's warm! Touch my POKéMON! It's shocking! | Zapped by my own team! | My hair didn't use to stand up like this.
RUSTY kindler Slugma | I light campfires with my SLUGMA. I light everything with my SLUGMA. | It's gone out! | We don't have a house anymore. It's fine. We like tents. We had tents.
MARLOWE bird Fearow,Swablu | Hot air rises! My birds don't even flap! | They didn't even fight! | SWABLU goes grey up here. I wash it on Sundays.
OPAL battle Makuhita,Capsakid | Hot sand is the best training floor! Quick feet! | Not quick enough! | Hop, hop, hop! See? Now you're training!
GRANT hiker Numel,Roggenrola | NUMEL never hurries. Neither do I. Take your time losing! | You were quicker about it. | It hasn't noticed the battle's over. Shh.
""",
"CINDER_CAVE_1F": """
SOOT hiker Geodude,Slugma | Watch your step! The red bits are lava! | I watched my step and forgot my team! | The grey bits are safe. The red bits are very much not.
EMBERLY picnic Vulpix | I'm roasting marshmallows! Want one? Beat me first! | It fell in! | The trick is a very, very long stick.
MAGNUS ruin Unown,Nosepass | There are letters on these walls! Or they're UNOWN! | They were UNOWN! | I thought I'd found a secret message. It said “hello” and flew off.
TINDER kindler Slugma,Vulpix | Who needs a sweater? Follow the glow! | My glow went out! | It's cooler up top, but where's the fun in that?
FERGUS belt Machop,Makuhita | I train in the hottest cave I could find! It builds character! | It built a headache. | I drink nine bottles of water a day. This is number eight.
ROSALIE lass Vulpix,Skitty | My VULPIX was born in here! She's showing me around! | Tour's over! | She keeps bringing me warm rocks. I have forty now.
PEBBLE young Geodude,Geodude | Rock beats scissors! Rock beats everything! | Rock doesn't beat you! | I should have picked paper.
CLEM fisher Shellder,Clamperl | They told me there's a lake of fire down here. What bites in it? | You do! | My line melted. My hook melted. I love it here.
BLAISE guitar Houndour,Tadbulb | This cave has the best echo on the island! One, two, three, four! | That was my last encore! | My strings snap in the heat. It adds to the sound.
HESTIA expertf Numel,Slugma | I've sat by many fires. This is the biggest. | You burn brighter. | Sit a while, child. Not there! That's lava!
CORBIN monster Charcadet,Numel | Is that a CHARCADET? A tiny knight made of fire? It's MINE, in case you were wondering! | A noble defeat! | It bows before every battle. I taught it that! It was already doing it.
SIENNA beauty Vulpix,Swirlix | A volcano facial is wonderful for the skin. | My mask cracked! | My SWIRLIX smells like caramel now. It's getting smaller.
TORBEN hiker Roggenrola,Geodude | The ladder's up ahead. I'm just catching my breath! | Now I need another break! | Three floors down and up again. My knees keep count.
DELLA rangerf Vulpix,Helioptile | It gets hotter from here on! Are you ready for that? | You're ready. | Lava light is easy on the eyes. Just don't look for the exit in it.
""",
"CINDER_CAVE_B1F": """
SMOLDER kindler Houndour,Slugma | Welcome to the warm floor! | You cooled it down! | The floor below this one is the hot floor.
RUBEN ruin Geodude,Geodude,Geodude | I dug for gold and found GEODUDE. And GEODUDE. And GEODUDE! | Gone, gone and gone! | I named them all Goldie.
LOTTIE picnic Capsakid,Vulpix | CAPSAKID gets spicier the hotter it is! Careful! | Too mild! | I sprinkle a bit of it on everything. It lets me.
BRICK belt Machop,Makuhita | I break rocks with my head! Watch! | My head hurts… | The rock's fine. I'm going to sit down.
TALLOW hex Misdreavus,Shuppet | A candle down here never goes out. Isn't that sad? Hee hee! | Poof! | I came to tell ghost stories. The lava kept interrupting.
KENNA battle Makuhita,Numel | I run laps around the lava pools! Try and keep up! | You lapped me! | Lap forty, and my shoes are only a little melted!
ORRIN maniac Shelmet,Karrablast | Bugs hate fire. Mine are brave about it! | Bravely beaten! | They're sweating. Can bugs sweat? I'll fan them.
SCORIA hiker Slugma,Slugma | SLUGMA have to keep moving, or they go stiff. Same here! | Stiff as a board! | Walk with me! No? Then walk past me, please.
WESLEY kidm Tadbulb,Unown | Question one: how hot is lava? Answer: don't test it! | I failed the test! | I wrote “very” and got half a point.
ANSELMA expertf Vulpix,Numel | My VULPIX and I have the same hairdresser. The cave. | Blown out! | A bit of ash gives it volume, dear.
GRIFF collector Unown,Nosepass | I collect shiny rocks! Mostly they're just rocks! | You're a gem! | There's a star piece down here somewhere. I can smell it.
HARLOW acem Magcargo,Helioptile | Only the serious ones come this deep. Are you serious? | Dead serious, I see. | Someone in a pointed hat ran through here. Seemed very sure they were lost.
PIPER lass Swirlix,Vulpix | Mom said not to talk to strangers. She didn't say anything about battling them! | Mom was right! | Don't tell Mom where the cave is. She'd love it.
TARN runm Doduo,Capsakid | It's a cave marathon! I'm in first place! I'm the only one! | Second place… | I'd stop for water, but there isn't any.
""",
"CINDER_CAVE_B2F": """
CALDERA kindler Slugma,Houndour | The deepest floor! The hottest floor! My favorite floor! | It's just a floor again. | I come down here to dry my laundry. Two seconds!
JARVIS ruin Nosepass,Unown | I've got a compass, and it points at my NOSEPASS! | It's pointing at you now! | We've been walking around each other for days.
SELMA picnic Vulpix,Tadbulb | I dropped my mitten, and it turned into smoke! It was my good mitten! | There goes my other mitten. | Why did I bring mittens to a volcano?
BLAZE young Charcadet,Pansear | I'm BLAZE! It's a name AND a warning! | Just a name, then. | My brother's called PUDDLE. He gets no respect.
AGNES hex Shuppet,Duskull | The flames dance for me. Watch them dance around YOU! | They only sat there! | One of those flames winked at you. I saw it.
HOLT belt Machoke | Sixty push-ups on hot stone! Sixty-one if you lose! | …Sixty-two. | My hands are toast. Well done on both sides.
PETUNIA aroma Capsakid,Sunkern | Chili flowers! They only grow by the lava! | Too hot to handle! | One petal per pot of soup. Two, and you call for help.
ROCKWELL hiker Roggenrola,Boldore | My father dug this tunnel! With a spoon! | He'd have liked you! | He had to be stubborn. Mom still has the spoon.
COLETTE lady Swirlix,Vulpix | I was promised a spa. This is NOT a spa! | I demand a refund! | It IS doing wonders for my shoulders, though.
SCORCH guitar Houndour,Numel | They told me my act needed more fire! | They'll want their money back! | I sang one high note and a rock fell on my drummer.
GEMMA rangerf Helioptile,Vulpix | People slip near the pools. Show me you're steady! | Steady as stone! | I put a rope up last week. It didn't last.
DUNCAN gent Numel,Magcargo | I take my tea down here. No need for a kettle. | A steaming defeat! | Milk? No? It would have boiled anyway.
FARRAH acef Vulpix,Capsakid | The way out is just behind me. I'm the last flame you'll have to pass! | Snuffed! | Take a big breath out there. It's all sweet and ashy.
BRONSON sailor Geodude,Slugma | I'm a sailor without a sea! The lava's all I've got! | Man overboard! Not really! Please, no! | The ferry captain wouldn't let me sail it.
""",
"ROUTE_205": """
MARISOL tubef Wishiwashi,Luvdisc | The tide washed me here! Or maybe I walked. | Washed away again! | I dig holes and the sea fills them. We're a good team.
CAPER young Shellder,Lombre | Last one to the palm tree is a rotten EXEGGCUTE! | That's me… | EXEGGCUTE heard that. It's not speaking to me.
SANTO guitar Lombre,Swirlix | Beach party! One song, one battle, no shoes! | The party's over! | DRIFTWOOD CITY lets me play by the canal. As long as I play quietly.
CORDELIA parasol Spritzee,Jigglypuff | I walk this beach at noon, when nobody else dares. | You dared! | JIGGLYPUFF sang, and the gulls fell asleep. It's lovely.
BUOY sailor Staryu,Lombre | I've sailed around the lagoon a hundred times. It's a small lagoon! | Blown off course! | Still, a hundred times!
WAVERLY swimf Luvdisc,Shellder | The lagoon's so clear I can see my toes! And your next move! | I only saw my toes! | There's nothing hiding in here but me.
ANCHOR swimm Staryu,Clamperl | I float! I don't sink! Ignore the name! | Glug! | My parents had plans for me. Boat plans.
""",
"ROUTE_206": """
STONE hiker Geodude,Nosepass | There's a tunnel through these cliffs. I dug the first inch! | An inch away from winning! | Someone else dug the rest. But who STARTED it?
LEDGER kidm Minccino,Unown | I'm counting the steps! Four hundred and… you made me lose count! | Four hundred and lost! | One. Two. Three. It's fine. I have all day.
HARRIET runf Doduo,Minccino | I run these stairs before breakfast! | I need breakfast… | It's nearly dinner. I live a long way down.
BOULDEN belt Machop,Makuhita | I'm holding this cliff up! Don't distract me! | It stayed up! | Between you and me, I think it does that by itself.
TERRA rangerf Helioptile,Shelmet | Rocks fall here now and then. Are you quick on your feet? | Quicker than the rocks! | ECHO TUNNEL is the safe way. Loud, but safe.
MONTY camper Tadbulb,Capsakid | I pitched my tent on a slope and slid all the way here! | Still sliding! | I'll try again higher up. For the view.
CLAIRE beauty Minccino,Helioptile | The wind up here did my hair. What do you think? | Blown away! | It took the wind three hours. Don't touch it.
""",
"ECHO_TUNNEL_1F": """
HOLLIS hiker Geodude,Roggenrola | HELLO! …hello… Sorry! I always do that at the door! | GOODBYE! …goodbye… | It answers every time. It's very good company.
CORA picnic Minccino,Clefairy | My lunchbox echoes. That means it's empty. | Empty-handed, too! | Echo, echo… sandwich, sandwich… It didn't work.
DIGBY ruin Unown,Nosepass | The old folk scratched pictures in here! I think this one's a DUCK! | It's ducking you! | It might be a map. A map of a duck.
SHOUTY young Loudred | MY WHISMUR EVOLVED! WE'RE BOTH VERY LOUD! | WE LOST! | THANK YOU FOR THE BATTLE! …battle… battle…
BASALT belt Machop,Machop | I carry one stone out every day. In a thousand years, no mountain! | You carried ME out! | Day four! Can't you tell?
TILLY lass Clefairy,Skitty | The CLEFAIRY dance here when nobody's watching. I'm nobody! | They stopped dancing! | Left, right, twirl. I'm learning.
QUARRY hiker Onix | See this ONIX? It IS the tunnel! Well, it made half of it! | It curled up! | It sneezed once. That's how we got the side passage.
ABACUS kidm Unown,Tadbulb | If an echo takes two seconds, how big is the cave? Hurry! | Big enough to lose in! | The answer's “bring a lamp”.
MINA battle Makuhita,Minccino | I practice my shouts in here! KIAI! | …kiai… | The echo sounded less sure than I did.
VICTOR gent Nosepass,Bronzor | I once dropped a coin in here. I'm still listening for it to land. | There! …No, that was me. | Ping! Did you hear that? No?
LUCAN collector Unown,Unown | I've found an E and an O. I'm after a C and an H! | OH… | They spell OE. It's a start.
NADINE psyf Munna,Natu | I heard your thoughts from the entrance. They echo. | You thought louder! | You were thinking about lunch. Everyone in here does.
GUS fisher Lombre,Shellder | An underground stream, they said! Bring your rod, they said! | They said a lot of things! | It's dripping. I've caught four drips.
SILAS acem Graveler,Helioptile | The echo tells me who's coming. You sounded strong. | I heard right. | Down the ladder, across, and up again. Mind your head.
""",
"ECHO_TUNNEL_B1F": """
CRYSTAL beauty Clefairy,Minccino | Blue crystals everywhere! They bring out my eyes! | Shattered! | Take a picture. Of me. The crystals can be in it.
TOLLIVER ruin Geodude,Unown | Every crystal down here has a tone. Ting! | Tonk. | This one's a B flat. Don't lick it.
SPELUNKA picnic Shelmet,Tadbulb | I'm the best cave explorer in my whole class! There are four of us! | Best of four. Not of five. | The other three are upstairs. They're scared of ladders.
HARMON guitar Loudred,Jigglypuff | One chord down here lasts a whole minute! | That was the longest minute of my life! | Don't clap! Please! It never stops!
GARNET lady Clefairy,Swirlix | I asked for one sapphire. Father bought the cave. | Then I'd like to return it. | He didn't really. But he asked the price.
OTTO hiker Roggenrola,Roggenrola | ROGGENROLA hear everything! They ARE ears! | They heard you coming and still lost! | Whisper something nice to them. They like that.
TESSA battle Machop,Meditite | I meditate by the crystals, and then I kick things! | Kicked out! | Breathe in. Breathe out. High kick.
ARCHIBALD expertm Nosepass,Graveler | I helped carve the ladders! Backwards! On a bet! | You bet well! | They hold. Mostly. Hold on tight.
MOLE maniac Shelmet,Karrablast | The best bugs live where it's dark! | You brought too much light! | My lamp's off so I don't wake them. I've walked into you twice.
DOREEN fanf Clefairy,Igglybuff | IGGLYBUFF bounces, and the echo bounces after it! | Boing… | Boing… boing… It's been an hour. Boing…
FELIX kidm Tadbulb,Pikachu | I brought my own lights! They bite! | Lights out! | TADBULB blinks when it's happy. It's the only lamp I need.
KESTREL bird Zubat,Golbat | My birds hate caves, so I brought bats! | They hung up on me! | They say the way up is on the far side. In squeaks.
AMOS ruin Nosepass,Sudowoodo | That tree's been here longer than the tunnel! …It moved! | It ran! | A tree. Underground. I should have asked questions.
RHEA acef Onix,Clefairy | The mountain's older than all of us. Show it some respect, and me some battling! | Respect. | Climb the ladder when you hear the wind. That's daylight.
""",
"ECHO_TUNNEL_2F": """
PORTER hiker Graveler | Fresh air! Smell that? It's coming from somewhere! | Out of breath! | I've been sniffing for the exit since noon.
WINNIE picnic Helioptile,Skitty | HELIOPTILE unfolds when the sun's near. Look, one ear's up! | Both ears down! | Follow the ear! That's what I'm doing!
CHAZ guitar Loudred,Loudred | Two amps! Zero neighbors! | Unplugged! | STONEHAVEN asked me to rehearse in here. They asked very quickly.
DELPHI psyf Natu,Munna | I dreamed of you. You were taller. | I woke up. | In the dream you turned left. I'd go right.
GROVER belt Machoke | I ran out of rocks to lift, so I'm lifting my POKéMON! | They're heavier than they look! | MACHOKE lifts me, I lift MACHOKE. Nobody's sure how.
MAVIS expertf Clefairy,Jigglypuff | In my day we had no ladders. We had cousins with strong shoulders. | My shoulders aren't what they were. | Say hello to my cousin on the way out. He's the ladder.
DUSTY ruin Geodude,Nosepass | One more dig and I'm retiring! I've said that eleven times! | Twelve! | Oh look, a pebble! One more dig!
TREVOR young Shelmet,Karrablast | My cave name is Shadow Fang! | My real name's TREVOR… | Can you call me Shadow Fang anyway? Just once?
ISADORA lady Minccino,Jigglypuff | I'm on a walking holiday. Nobody mentioned the walls. | Nobody mentioned you, either. | STONEHAVEN has a proper inn. Please say it has an inn.
BECK runm Doduo,Minccino | Ladders are just stairs for people in a hurry! | You were in a bigger hurry! | Down two, up three. Best training there is.
PERCIVAL gent Bronzor,Unown | I polish my BRONZOR with cave dew. Observe the shine! | I saw my own defeat in it. | You have something on your cheek, by the way. I saw that, too.
TAMSIN rangerf Helioptile,Lombre | I bring lost people out of here. You look like you know the way! | You do know the way! | Someone's always lost in here. Usually it's DIGBY.
CROFT acem Onix,Graveler | One last wall before STONEHAVEN! That's me! | You walked through it. | LEADER GARROW likes that sort of thing.
JOSIAH hiker Roggenrola,Boldore | Hold it! Which way did you come from? I need to go there! | Backwards it is! | Down, across, up. No. Up, across, down. I had it a minute ago!
""",
"ROUTE_207": """
MIDGE bug Shuppet,Shelmet | My bug net caught a ghost! It went straight through! | The ghost got me! | It keeps coming back into the net. I think it likes it.
TATTER hex Duskull,Phantump | You look warm. May I stand near you? Hee hee! | Ice cold! | I'm only teasing. Mostly.
FENWICK camper Murkrow,Nuzleaf | Whoever goes into GLOOMWOOD at night comes out in the morning! Spooky! | It IS spooky! | It takes about that long to get through.
LUCY lass Pumpkaboo,Skitty | I'm not scared! You're scared! | Fine, I'm scared! | Will you walk behind me? Not too close. Not too far!
BARROW ruin Duskull,Unown | An old road runs under these trees. It has lanterns and everything! | Who turned out the lights? | The lanterns used to burn all night. Now there's nobody to ask.
SABLE psyf Munna,Misdreavus | I see a dark wood in your future. It's right there. | I didn't see THAT. | You'll meet someone in a tall hat. That's not a vision. I just saw them go in.
MURK bird Murkrow,Hoothoot | MURKROW picks up anything shiny. Mind your buttons! | It dropped everything! | Is this your button? No? Then whose is it?
""",
"GLOOMWOOD_EDGE": """
HOBBS camper Phantump,Nuzleaf | I pitched my tent by a nice stump. The stump moved! | It was a PHANTUMP! | It's asleep in my sleeping bag. I'll stand.
GRUNT gloamm Poochyena,Shuppet | Halt! TEAM GLOAM turned off these lanterns, and they're staying off! | You're glowing! Stop it! | It's a big wood. We had to climb a lot of ladders.
LAMBERT kidm Hoothoot,Tadbulb | My night-light ran out! Is that a battle? Does it glow? | Dark again! | TADBULB, blink twice if you see the path.
PRUDENCE hex Shuppet,Misdreavus | I've lived here all my life. Who are all these new people in hats? | Even you beat me! | The mist was never this thick when the lanterns burned.
GRUNT gloamf Murkrow,Zubat | You there! Do I look scary in this mist? | You didn't have to answer! | I practiced my laugh all morning. Mwa… ha? No?
BIRCHAM ruin Nosepass,Phantump | My NOSEPASS says north is that way. The trees say it isn't! | I should have asked the trees! | When a tree and a compass disagree, leave.
ODETTE picnic Pumpkaboo,Clefairy | I only came to pick mushrooms! | I picked the wrong day. | Don't eat the ones that hum.
GRUNT gloamm Grimer | SELWYN says the dark is kind. It's certainly quiet! | You ruined the quiet! | My GRIMER doesn't mind the dark. It's never been this happy.
CASPER psym Drowzee,Natu | There's someone behind you. …There's always someone behind you. | It was me! | Don't turn around. It's shy.
GRUNT gloamf Duskull,Shuppet | We walk softly, we wear black and we never, ever trip over roots! | Oof! | That wasn't a root. That was a PHANTUMP. I said sorry.
MERCY fanf Pumpkaboo,Milcery | PUMPKABOO light up at night, dear. Better than any lantern! | Blown out! | I've got three on my porch and one in the pantry.
WALDO collector Unown,Unown | I came here to look for UNOWN. Now nobody can find ME! | You found me! | I'm behind the tree. No, the other tree.
GRUNT gloamm Zubat,Poochyena | Nobody passes! The path's a secret! Even I don't know it! | Then YOU tell me the way out! | Left at the crooked tree. They're ALL crooked!
HYACINTH aroma Exeggcute,Sunflora | Night flowers bloom here. TEAM GLOAM stepped on every one of them! | My poor petals… | They grow back. Good things do.
GRUNT gloamf Houndour,Murkrow | Pointed hats keep the mist off. It's not a fashion thing! | It's a little bit a fashion thing. | You get used to it. Doorways are the problem.
RAVEN acef Misdreavus,Nuzleaf | I hunt people who bully POKéMON. Are you with the hats? | You're not one of them. Good. | There are more of them deeper in. Keep your team close.
""",
"GLOOMWOOD_DEPTHS": """
GRUNT gloamm Duskull,Golbat | Lost, little light? So are we! I mean, no, we're not! | We are! We're so lost! | I've been following that other grunt. He's been following me.
SPINDLE maniac Shelmet,Ariados | Webs all over the paths! Isn't it cozy? | You brushed right through! | Mind the big one. It has my hat.
GRUNT gloamf Mightyena | You're too bright! Turn yourself down! | Click. There I go. | How do you stay so cheerful in here?
OSWIN expertm Haunter,Phantump | I've met every ghost in this wood. Lovely people. | See? You've made a friend. | They ask about you. “Who's the one with the lamp?”
TEMPEST guitar Loudred,Murkrow | I write sad songs. This place writes them for me! | Oh, that's a good last line. | It's called “Mist My Bus”. You'll cry.
GRUNT gloamm Grimer,Shuppet | Password! | That's not the password, but it worked. | It was “lamp”. We thought nobody would guess.
LOTTE lass Clefairy,Pumpkaboo | I promised my brother I'd find the lost lanterns! | Now who'll find me? | They're all still hanging there. They've just gone dark.
GRUNT gloamf Sableye | Shiny! My SABLEYE wants your badges! | It wants to go home! | It ate my flashlight. That's why I joined up, really.
GRIMWALD hex Haunter | The mist tells me names. Yours is lovely. | It didn't tell me THAT. | It says goodbye. It says it slowly.
GRUNT gloamm Murkrow,Houndour | We blew out two hundred lanterns! I did six! | You blew ME out! | I only have small lungs.
THADDEUS gent Bronzor,Sinistea | One simply must take tea at midnight. | The cup is cracked! | It's a ghost, you know. The tea. It's still quite good.
GRUNT gloamf Misdreavus,Duskull | Dark woods, dark hats, dark thoughts! Boo! | You were supposed to jump! | I'm told I have a friendly face. It's a real problem.
ELSPETH picnic Hoothoot,Exeggcute | I've been here since the lanterns went out. I made a soup! | Soup's cold! | It's mushroom. Probably mushroom.
GRUNT gloamm Zubat,Golbat | My bats see everything! With their ears! | They didn't hear you coming. | They want hats, too. Do you know how hard it is to fit a bat?
WYATT rangerm Nuzleaf,Mightyena | A ranger never leaves a trail. That's why I can't find mine! | Lead the way, then! | If you light one lantern, I can find the rest.
GRUNT gloamf Houndoom | ADMIN VESPER said one of you would come. She said to be brave! | I was brave for a while! | She's waiting by the town road. She isn't scared of anyone.
""",
"GLOOMWOOD_HEART": """
GRUNT gloamm Golbat,Shuppet | You came this far in the dark? Without a hat? | Hats off. | I took this job for the hat. I won't lie.
BRISTLE maniac Venomoth,Shelmet | Moths come for the light. No light, no moths! Those hats ruined my hobby! | Fluttered off! | Light one lantern, and they'll all be back. All nine hundred.
GRUNT gloamf Mightyena,Murkrow | This is the heart of the wood. It beats very slowly. Listen! | That was my own heart. | Thump, thump. It's still going pretty fast.
ALTHEA psyf Drowzee,Munna | The trees dream here. I'm trying to read over their shoulder. | You woke them up! | They dream about light. Every single one.
GRUNT gloamm Muk | My MUK put out a lantern by hugging it! | It hugged the ground! | It's a good hugger. It just doesn't let go.
JERICHO belt Machoke,Makuhita | I train blindfolded! In here it makes no difference! | I didn't see that coming! | Is it off? Is the blindfold off? I honestly can't tell.
GRUNT gloamf Duskull,Haunter | Boo! …Did that one work? | It never works! | The other grunts make me stand at the back.
ESMERELDA hex Misdreavus,Haunter | My great-grandmother planted this tree. She's still in it. She says hello. | She likes you better than me! | She wants the lanterns back on. She was reading.
GRUNT gloamm Houndour,Grimer | We're nearly out of matches. I mean, we don't need matches! | Forget I said matches! | The one by the north gap has the last box.
LINUS young Hoothoot,Phantump | I followed a PHANTUMP in, and now I live here! | It was a good life! | It shares its berries. It knows I'm lost. It's very kind about it.
GRUNT gloamf Sableye,Zubat | Admit it! It's prettier in the dark! | Everything looks better when you win. | Fine. I miss colors. I had a yellow scarf.
AUGUST expertf Exeggutor | That's no palm tree, dear. That's my EXEGGUTOR. | It fell right over! | Three heads, and none of them brought a lamp.
GRUNT gloamm Mightyena,Shuppet | Last warning! After me there's only one more warning! | That was the warning. | He's got the matches. You didn't hear it from me.
SILVANA beauty Misdreavus,Clefairy | Moonlight is so much kinder than sunlight. | And you're not kind at all! | Oh, you are. I can tell. It's the ghosts. They like you.
FABIAN dragon Swablu,Bagon | My dragons fear nothing! Except this place! | They're hiding behind me! | They'd like to leave. So would I. After you.
OPHELIA acef Haunter,Nuzleaf | You can feel the wind from the north gap. Someone's standing in it, though. | A light in the dark. That's you. | One lantern lights the next. That's how it always worked in here.
""",
"ROUTE_208": """
LILAC aroma Bellossom,Petilil | Every hedge has a secret. Mine is that I'm lost in them! | Pruned! | I planted this hedge, too. It got away from me.
QUENTIN gent Kirlia,Exeggcute | A stroll, a flower and a fair fight. | Two out of three. | One does feel better for it. Good day!
ROSETTA lady Swirlix,Clefairy | I match my POKéMON to the blossoms! | You clash! | Next spring we're all wearing yellow.
JULES kidm Bronzor,Unown | I'm cutting class! It's a gardening class! | Cut down! | The teacher's behind that hedge. Act natural.
ZINNIA beauty Milcery,Spritzee | Smile! LUMEN CITY can see you from here! | I blinked! | You can't see one star over the city. Only lamps.
VAUGHN bird Pidgeotto,Swablu | They built their nests in a perfect row, just like the hedges! | Scattered! | Even the birds are tidy here.
HESTER fanf Pikachu,Jigglypuff | Have you seen people in tall hats? They walked right over the tulips! | Well, you mind your step, at least. | They went into the old lamp store. Nobody's bought a lamp there in years.
""",
"GLOAM_HIDEOUT_B1F": """
GRUNT gloamm Grimer,Zubat | This is a lamp store! We sell no lamps! Goodbye! | You didn't even buy anything! | It's hard to hide under a sign that says LAMPS.
GRUNT gloamf Murkrow,Shuppet | Who left the door open? You're letting the light in! | You're letting the light win! | We take turns on door duty. It's always my turn.
GRUNT gloamm Poochyena,Mightyena | My POOCHYENA can smell a flashlight a mile away! | It can smell trouble now! | It's got a cold. Damp basement.
GRUNT gloamf Golbat | One intruder! I count one! Do I get a prize? | I'm out for the count. | Last month's prize was a candle. We weren't allowed to light it.
GRUNT gloamm Drowzee,Duskull | The mind reader keeps finishing my sentences! | “I lost.” He said that, too! | He's in the deepest room. He told me you'd ask.
GRUNT gloamf Houndour,Misdreavus | Down here it's always bedtime! | Nighty night! | We've got forty beds and one blanket.
GRUNT gloamm Muk,Shuppet | I guard the ladder! Nobody asked who guards ME! | I could have used a guard. | It's drafty by the ladder. I've asked for a scarf.
""",
"GLOAM_HIDEOUT_B2F": """
GRUNT gloamf Mightyena,Golbat | Shh! ADMIN CORVIN is working, and he hates noise! | That was very loud! | He can hear you breathe from two floors away.
GRUNT gloamm Grimer,Grimer | We moved the machine down here ourselves! My back! | My back again! | It hums all night. He says it's thinking.
GRUNT gloamf Sableye,Duskull | We used to be nobody. Now we're nobody with matching hats! | It's a nice hat, though. | My old job was selling ice cream. I think about it a lot.
GRUNT gloamm Haunter | When the lights go out for good, nobody will see me lose! | You saw that? | It's dark. I can say it slipped.
GRUNT gloamf Murkrow,Houndoom | SELWYN promised us stars! Real ones! When did you last see one? | I'm seeing some now! | You can't, not from LUMEN CITY. He isn't wrong about that.
GRUNT gloamm Golbat,Muk | You're one floor from the ADMIN! He'll switch you off! | Switched off! | Between us? He frightens me. He never blinks.
GRUNT gloamf Misdreavus,Mightyena | Mind reader, tell me! Will I win this one? …He said no! | He was right! | I asked if I'd ever be happy. He said “ice cream”.
""",
"LUMEN_TOWER_2F": """
CLERKLEY kidm Bronzor,Unown | This is the second floor: numbers! We count things! | Minus one! | I count staplers. There are nineteen. There were twenty.
DEXTER psym Kadabra | I type with my mind. It's faster. And louder. | Error! | My coffee floats, too. HR has asked me to stop.
MINERVA acef Magneton,Minccino | My meeting's in two minutes. That's plenty! | I'll be early, then. | It could have been a letter.
BARTLEBY gent Exeggcute,Bronzor | I would prefer not to. …Oh, very well! | I would have preferred to win. | The stairs are over there. I'd prefer not to.
PENNY lass Pikachu,Clefairy | It's bring-your-daughter-to-work day! And my POKéMON! | Dad! I lost! | I'm the boss of this desk. I made a sign.
""",
"LUMEN_TOWER_3F": """
LORRAINE lady Swirlix,Jigglypuff | Third floor: gifts, hats and heartbreak! | Heartbreak it is! | Try the hats. Everybody tries the hats.
BASKET fanm Miltank | I carry the bags. I've been carrying them since spring! | Dropped them all! | She's in the changing room. She went in last week.
GIDEON rich Meowth,Minccino | I'll take one of everything! Including your badges! | Not for sale, then. | Can I at least buy the shelf?
FIFI beauty Spritzee,Milcery | One spray of this, and you'll forget your name! | What was I doing? | It's called “Evening Tide”. It smells like SLOWPOKE.
MORTIMER expertm Bronzor,Drowzee | I came up to use the bathroom. That was in March. | I'll sit down, then. | They have a chair department! It's all I need.
""",
"LUMEN_TOWER_4F": """
VIOLETTA acef Kirlia,Clefairy | Fourth floor: battle fashion! It's what you wear AND how you win! | Out of season! | Green is in this year. Ask my KIRLIA.
SPARK young Tadbulb,Magnemite | I fix the lights up here! With my POKéMON! Don't tell them! | Blown a fuse! | It's cheaper than an electrician, and it purrs.
HUGO sailor Pelipper,Staryu | I can see my ship from up here! She's leaving! | She left! | It's fine. She comes back Tuesday.
JOSETTE breederf Happiny,Igglybuff | I'm shopping for baby POKéMON! Very small hats! | Too cute to win! | HAPPINY carries a stone and calls it an egg. I don't correct her.
CLIVE collector Unown,Metang | I collect elevator buttons. The lift's out. Want to see? | You pushed my buttons! | That's a 7. That's a 12. That one's a doorbell.
""",
"LUMEN_TOWER_5F": """
GALILEA psyf Kirlia,Munna | We used to watch the stars from here. Now we watch the lamps. | A shooting star! | If the city went dark for just one night, you'd see all of them.
COSMO kidm Clefairy,Metang | I know every star by name! I've seen three! | That makes four! | I'll see the rest one day. I've got a list.
VANCE gent Kadabra,Bronzong | From this window I can see everyone in LUMEN CITY. You walk very fast. | And battle faster! | You stopped to look at the fountain. Everyone does.
ADELE acef Lanturn,Clefable | A battle at the top of the city! Don't look down! | Down I went! | You can see DUSKMOOR's lighthouse from here. It's been dark for a long time.
ORBIT maniac Shelmet,Venomoth | Moths fly up here for the lights! All five floors! | Drawn to defeat! | They get tired and take the stairs back. I've seen it.
""",
"ROUTE_209": """
BLIZZ young Delibird,Cetoddle | Snowball fight! …I forgot to bring snow! It's right there! | Cold feet! | I made a snow TRAINER. It beat me, too.
EDELINE picnic Swablu,Clefairy | The air's thin up here. So's my patience! Battle! | Out of air! | Breathe slowly. Look at the sea. Better?
BJORN hiker Boldore,Graveler | I've climbed this mountain in every weather! Today's is “more”! | Snowed under! | Yesterday's was “sideways”.
CARDIGAN fanf Cetoddle,Pikachu | I knit sweaters for POKéMON! This one's a size CETODDLE! | You've dropped my stitches! | It doesn't need one. It just likes the pocket.
FALCON bird Fearow,Skarmory | Nothing flies higher than us! | Nothing falls farther, either. | SKARMORY hums in the cold. It's the feathers.
TUNDRA runf Dodrio | I'm racing the snow to the top! | The snow won! | It always does. I'll catch it on the way down.
IGOR belt Machoke,Hariyama | I bathe in the snow! It makes me strong! And blue! | B-b-beaten! | I can't f-feel my t-toes. That's how you know it's w-working.
""",
"FROSTVEIN_CAVE_1F": """
NORA picnic Cetoddle,Delibird | Slippery! Slippery! Slippery! …Oh, hello! | I slipped! | Once you're on the ice, you're going all the way across. Wheee!
GRUNT gloamm Golbat,Grimer | My GRIMER froze to the floor! Come back later! | It's stuck AND beaten! | I'm chipping it out. It thinks this is a game.
YVES gent Glalie | I came for the ice. It's an excellent year. | A chilled defeat. | A single cube in a glass, and you can taste the mountain.
SVEN hiker Boldore,Cetoddle | CETODDLE eats ice! We've been digging for a week! It's been eating for a week! | We're full. | We're halfway to the other side. One bite at a time.
GRUNT gloamf Mightyena,Murkrow | They said “wear a hat”. They didn't say “wear boots”! | My toes! | ADMIN CORVIN isn't even cold. I don't think he noticed.
PEARL lass Clefairy,Milcery | My reflection's in the wall! There are nine of me! | Nine of me lost! | Hi! Hi! Hi! They're all very friendly.
OLAF belt Machoke,Makuhita | I can stand on one leg on ice! Look! LOOK! | Did you see it? Before I fell? | Two seconds! A record!
GRUNT gloamm Houndoom | HOUNDOOM keeps us warm. That's an order! Sort of! | Fire's out! | We huddle. Nobody talks about it.
FREYA battle Meditite,Delibird | A calm mind doesn't feel the cold. Mine is VERY calm! | It's f-f-fine! | I'm c-c-calm. So c-c-calm.
TOBIAS ruin Unown,Onix | Something's frozen in the wall! It's me! It's a mirror! | It's still me! | It's been a confusing morning.
GRUNT gloamf Haunter,Shuppet | We're digging out something shiny for SELWYN! Oh, I wasn't supposed to say! | I wasn't supposed to lose, either! | It glows like a night-light. I'd like one for my room.
SOLVEIG aroma Lilligant | A flower that blooms on ice. Isn't she brave? | The frost got her! | She'll open again by morning. She always does.
JONAS fisher Shellder,Seel | I cut a hole in the ice, and there's more ice! | There's more of YOU! | I'm nine feet down. The fish are laughing at me.
BRITTA rangerf Delibird,Lombre | Don't run on the ice. People slide into me all day long! | You slid right past me! | Down the ladder it gets colder. Button up!
""",
"FROSTVEIN_CAVE_B1F": """
GRUNT gloamm Duskull,Golbat | Freeze! …Get it? Because of the ice? | Nobody laughs in this team. | I've got more! What did the ice say to the… no? Okay.
LARS guitar Loudred,Magneton | Ice guitar! Three songs, and then it melts! | One song! | The solo dripped on my shoes.
INGA lady Clefable | The palace of ice! I've been queen here for an hour! | I give up my crown. | It was made of ice. It's in my hair now.
GRUNT gloamf Sableye,Misdreavus | SABLEYE keeps licking the glowing ice! Its tongue is stuck! | It let go! Thank you! | It's stuck again.
EINAR dragon Bagon,Dratini | Dragons can't stand the cold. That's exactly why we train here! | Can't stand at all! | DRATINI's in my jacket. It's not coming out.
SNORRI hiker Graveler,Boldore | This ice is older than people! Don't tell it about people! | It heard! | It cracked. I think it's upset.
GRUNT gloamm Muk | No entry! TEAM GLOAM is thawing something! | We're thawing slowly. | We only have one hair dryer. And no plug.
FINLEY young Cetoddle,Cetoddle | Two CETODDLE! They skate! I fall! | We all fell! | Hold their fins and don't let go. That's the secret.
HILDA expertf Lapras | My LAPRAS has carried me across every bay in LUMARA. | Not this one, it seems. | She hums when she's happy. Hear that? She doesn't mind losing to you.
GRUNT gloamf Houndour,Mightyena | You're from GLOOMWOOD! You lit the lanterns! I'd just got used to the dark! | Now I'm used to losing. | The mist lifted, and I saw the stars. Don't tell anyone I liked it.
MIKKEL runm Doduo,Dodrio | Ice sprints! You don't stop until you hit something! | I hit something! | It was the wall. It's always the wall.
EIRA psyf Kirlia,Munna | The ice remembers the night the star fell. It's still a little bit warm in the middle. | You're warm all the way through. | Put your ear on the wall. That's not water. It's singing.
GRUNT gloamm Shuppet,Haunter | They told me the ice was starlight. I licked it. It's just ice. | Just ice… | …It did taste a bit like summer.
SOREN acem Glalie,Lanturn | Down here, only the light in the ice shows you the way. | And you follow it well. | One more ladder down. A quiet man in a tall hat went that way. He didn't blink.
""",
"FROSTVEIN_CAVE_B2F": """
GRUNT gloamf Golbat,Haunter | ADMIN CORVIN said “no noise”. Can we battle in a whisper? | (I lost!) | (Good battle!) (Mind the ice!)
ASTRID acef Cloyster | Cold as ice, hard as a shell. Come and try! | You found the pearl. | It won't open for just anyone.
GRUNT gloamm Mightyena,Muk | I carried that ice all morning! It's melting in my pocket! | My pocket's wet! | Did he say to keep it cold? He DID say to keep it cold.
KASPAR ruin Unown,Metang | A star broke right here, and its light ran into the ice! I can prove it! | You broke my proof! | It only glows when somebody nearby is happy. I wrote that down.
GRUNT gloamf Murkrow,Sableye | One more job, and then it's dark forever! And then… what do we do then? | I never thought that far. | Maybe I could open an ice cream shop. In the dark?
RAGNA battle Hitmonchan | I punch icicles before they land! | One landed. | It's good for the reflexes. And for the ears. Ting!
GRUNT gloamm Houndoom,Golbat | We're the last guards! It's just us and ADMIN CORVIN from here! | Now it's just him! | He told us to go home. He didn't even look up.
VALDIS dragon Shelgon,Dratini | A dragon sleeps in every glacier. I woke mine for you! | Back to sleep. | LEADER TAVIA taught me to be patient. It took ages.
TORSTEN hiker Onix,Graveler | Three floors of ice, and you're not even shivering! | I'm shaking, though! | SKYREACH is just above us. You can smell the cocoa.
LUMI lass Clefairy,Pikachu | The ice glows when I giggle! Watch! Hee hee! | It's glowing at YOU! | It's glowing so much! It must like you!
MAGNA expertm Glalie,Boldore | I came here to be alone with my thoughts. I only have four. | That's a fifth: I lost. | One of them's a song. The other three are soup.
GERDA fanf Cetoddle,Clefairy | I bring blankets for the wild ones. Who are these people with the hats, dear? | You're quite warm, dear. | I gave the hats a blanket, too. They looked so cold.
IVAR swimm Walrein | The water under the ice is perfect! Come in! | I'll get out, then. | No? Nobody ever comes in.
SIGRID acem Skarmory,Dratini | One more turn, and you're out in the snow. If the quiet one lets you. | He'll have to. | I tried to pass him. He looked at me, and I forgot why.
""",
"ROUTE_210": """
AURELIA acef Clefable,Kirlia | Everyone on this road has eight badges. Everyone wants one more thing. | I want a rest. | The LEAGUE has five doors. They only open one way.
MAXIMUS belt Hariyama,Machoke | I trained for ten years to stand on this road! | Ten more… | It's a good road. I don't mind staying.
BELLONA battle Hitmontop | No stairs, no wind, no luck! Only skill! | It was skill, all right. | I'll be waiting for the rematch. Bring snacks.
CONRAD expertm Exeggutor,Bronzong | Calm hands win battles, child. Look at mine. | They're shaking! | It's the wind. It's always the wind.
SERAPHINA dragon Altaria | My dragon sings before every battle. Listen well! | The song's over. | She's still humming. It's your tune now.
LEOPOLD gent Lanturn,Clefable | I knew CALDER when he was just a boy with a lamp and a big smile. | He'll enjoy meeting you. | He hasn't changed. The lamp got bigger.
TALIA rangerf Lombre,Skarmory | The last ranger on the last road! Show me what the islands taught you! | They taught you well. | Think of everyone you met on the way. They're all cheering.
""",
"LUMARA_SHRINE": """
GRUNT gloamf Haunter,Golbat | The torches went out on their own! Isn't that great? …Isn't it? | I don't like it here. | I want to go home. Is it still light at home?
GRUNT gloamm Houndoom | We won't let you wake it! Wait, no! We won't let you STOP us waking it! | I'm all mixed up! | Something down there breathed in, and my lamp went out.
GRUNT gloamf Sableye,Mightyena | ADMIN VESPER hasn't said a word for an hour. She's just staring at the dark. | You brought the light back… | Go on. Somebody should talk to her.
""",
"CORALPORT_CITY_GYM": """
VOLTA lass Tadbulb | One little shock, and you'll dance all the way out! | I'm the one dancing! | LEADER MARLO says I'm a bright spark!
AMPERE kidm Magnemite,Pikachu | A GYM trainer's job is to wear you down! | Worn out! | My battery's flat. Tell LEADER MARLO I tried!
RIFF guitar Pikachu | You have to get past the band first! | We're off the stage! | LEADER MARLO's on lead guitar. We just carry the cables.
""",
"MOSSGROVE_TOWN_GYM": """
FROND aroma Petilil,Sunkern | Mind the branches! And mind my SUNKERN! | Snapped! | We water the GYM twice a day. Bring boots.
THICKET rangerm Nuzleaf | LEADER FEN's upstairs in the leaves. You're down here with me! | Up you go! | She can hear you coming. The branches tell her.
PETAL lass Cottonee,Exeggcute | I grew up in this GYM! In that flowerpot! | Uprooted! | I don't fit in it anymore. I've tried.
""",
"EMBERFALL_TOWN_GYM": """
FORGE kindler Slugma,Houndour | LEADER BRANN heats the floor. I heat up the challengers! | Cooled down! | You smell like smoke. That's how we say welcome.
STOKER hiker Numel,Magcargo | I shovel the coal around here! | Shoveled aside! | Six buckets a day. LEADER BRANN likes it toasty.
FLARE lass Vulpix,Vulpix | Twelve tails! Count them! | They're all drooping! | They shed. In a GYM full of fire. It's a problem.
""",
"DRIFTWOOD_CITY_GYM": """
RIPTIDE swimm Lombre,Staryu | The floor's slippery, and so am I! | Slipped up! | LEADER NERISSA never slips. She glides.
LAGUNA swimf Luvdisc,Clamperl | Listen! LEADER NERISSA's singing. You'll miss it if we battle! | I missed a note. | It's a new song. I think it's about you.
DEWEY tubem Lombre | I'm the youngest one in the GYM! I get to hold the towels! | I dropped the towels! | They're all wet. Everything's wet here.
""",
"STONEHAVEN_TOWN_GYM": """
GRANITE belt Machop,Geodude | Rule one: don't move. Rule two: see rule one! | I moved! | LEADER GARROW stood still for a week once. A bird moved in.
ROXIE battle Makuhita,Nosepass | You don't climb a mountain by looking at it! | You climbed right over me! | One step at a time. That's the whole secret.
COBB ruin Roggenrola,Sudowoodo | Some of these rocks are trees! Some of these trees are rocks! | I'm between a rock and you! | Water the ones that wiggle.
""",
"DUSKMOOR_TOWN_GYM": """
SHADE hex Shuppet,Duskull | Come closer. Closer! I can't see you! | There you are. | LEADER MORWEN keeps it dark so that everyone feels brave.
PHANTOM ninja Haunter | You didn't see me! I'm a shadow! | You saw me the whole time? | I practiced behind a curtain. My feet stuck out.
DUSK psym Drowzee,Misdreavus | In the dark, everybody's the same size. | You're bigger. | LEADER MORWEN will be pleased. She likes a bright visitor.
""",
"LUMEN_CITY_GYM": """
NOVA psyf Kirlia,Natu | LEADER ORIN's back! He told us you'd come at exactly this minute! | He told us that, too. | He knew he'd be kidnapped, you know. He packed a lunch.
ZENITH psym Kadabra | I'll guess your next move! …Is it a move? | It was a move! | I'm right about half the time. It's a gift.
QUILL gent Bronzor,Exeggcute | These floors will send you round in circles, my friend. | Round and round I went! | Think where you'd like to be. Then go the other way.
""",
"SKYREACH_TOWN_GYM": """
WYVERN dragon Bagon,Swablu | No tricks, no walls! Just a long hall and dragons! | Grounded! | LEADER TAVIA says a straight road is the hardest one.
AERIE bird Skarmory,Altaria | The wind blows right through this GYM! We like it! | Blown away! | Close the door on your way out. No, leave it open.
DRAKE dragon Dratini,Shelgon | I've been hugging this DRATINI for three days! It worked! We're friends! | We're sad friends! | Dragons are shy. They just look fierce so nobody asks.
""",
"BLOSSOM_ISLE": """
MARINER swimm Staryu,Lombre | You don't get many people out here! Let's make the most of it! | That was the most of it! | The water smells of flowers here. It's nice, until you swallow some.
LILY swimf Luvdisc,Wishiwashi | I swim here for the petals! They stick to my cap! | My cap came off! | I look like a cake. It's worth it.
DAISY aroma Sunflora,Cottonee | THISTLE lets me pick one flower a day. I've been choosing since dawn. | You picked the right POKéMON. | The blue one. No. The yellow one. No…
BARLEY breederm Skitty,Igglybuff | Fresh air, soft grass and no roads! It's perfect for little ones! | They want a nap now! | They found a sunny patch and stopped. So did I.
""",
"TIDEPOOL_CAY": """
SPLASH tubem Clamperl,Lombre | Did you know that if you stand in a pool, you're a tide pool POKéMON? | I'm a tide pool loser. | A STARYU sat on my foot. We're neighbors now.
CURRENT swimm Staryu,Shellder | I'm swimming to WRECK REEF for treasure! | You're the treasure hunter! | I've found an anchor. I can't lift it. I can't leave it, either.
DRIFT swimf Wishiwashi,Luvdisc | I don't swim. I drift. | I drifted off. | One day I'll end up somewhere nice. Oh! I did!
""",
"TIDEPOOL_GROTTO": """
MARSH fisher Lombre,Whiscash | It's wet, it's dark and it's all mine! | It's all yours! | My umbrella's for the ceiling. It drips.
""",
"HOLLOW_ROCK": """
SURGE swimm Staryu,Clamperl | The tide pulls hard around here! Hold on to something! | I let go! | There's a rock behind you. Well, there's rock behind everybody.
TIDA swimf Shellder,Lombre | Hum along! Hmmmm! The rock starts it, I finish it! | Off-key! | It's a low note. You feel it in your teeth.
""",
"HOLLOW_ROCK_CAVE": """
CAVERN hiker Onix | I came for one night. That was before I lost the door! | Show me the door! | It's behind you! It was behind you the whole time!
SHARD ruin Unown,Sudowoodo | The miner says there's nothing here. That's what he WANTS us to think! | There's nothing here… | …Or IS there? No. There isn't.
""",
"WRECK_REEF": """
ABYSS swimm Clamperl,Lanturn | It's deep on the far side. Something down there has a light! | It was my LANTURN. | It swims ahead of me at night. I've never once been lost.
MORAY swimf Staryu,Luvdisc | I dive for spoons! The ship had hundreds of spoons! | You scooped me up! | Two hundred and six spoons. No forks. Isn't that strange?
""",
"WRECK_REEF_CABINS": """
STOWAWAY young Phantump,Minccino | I hid on this ship to see the world! It hasn't moved in years! | I've been found! | Nobody told me it was a wreck. The beds are comfy.
MADAME psyf Misdreavus,Sinistea | Cabin twelve. I booked it for one night, some time ago. | Do ring for the steward. | The steward's a SINISTEA. The service is excellent.
""",
"STARFALL_ISLE": """
NEBULA swimf Lanturn,Luvdisc | Float on your back and look up! Now battle! | I'm still looking up! | The stars don't wobble. That's you. That's the waves.
METEOR swimm Staryu,Golduck | I heard a star fell here! I dive for the pieces! | I fell, too! | This one's a bottle cap. This one's a shell. This one… is a bottle cap.
""",
"STARFALL_CRATER": """
LUNA psyf Clefairy,Kirlia | Put your hand on the ground. It's still warm. | So are you. | STELLA says the star was lonely. Can stars be lonely?
ORION collector Metang | Metal from the sky! It walked up and joined me! | Back to earth! | It has four legs and no eyes, and it always knows the way home.
""",
}

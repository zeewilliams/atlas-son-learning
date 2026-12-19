"""ATLAS — Star Early Literacy, word-level strands.
Phonological Awareness, Phonics & Word Analysis, Print Concepts, Fluency, Finding Meaning (Vocabulary).
Every list entry is hand-written. Distractors are chosen to catch real errors
(same first LETTER but different first SOUND, look-alike words, near-miss meanings).
"""

PA, PH, PC, FL, VO = ("Phonological Awareness", "Phonics & Word Analysis", "Print Concepts",
                      "Fluency", "Finding Meaning (Vocabulary)")


def add_all(B, must):
    # ------------------------------------------------------------ PHONOLOGICAL AWARENESS (70)
    # Rhymes that are spelled DIFFERENTLY, so the child must listen, not match letters.
    RHYME = [
        ("night", "kite", ["nine", "note", "nest"]), ("blue", "shoe", ["blow", "bulb", "boat"]),
        ("bear", "chair", ["bean", "barn", "cheer"]), ("eight", "gate", ["egg", "get", "goat"]),
        ("two", "zoo", ["toe", "ten", "tooth"]), ("rain", "plane", ["rail", "ran", "rich"]),
        ("bee", "key", ["bed", "kit", "bean"]), ("toes", "nose", ["toss", "nest", "toast"]),
        ("boat", "note", ["boot", "bat", "nut"]), ("said", "red", ["sad", "seed", "rod"]),
        ("four", "door", ["foam", "dear", "fur"]), ("sky", "pie", ["ski", "pig", "skip"]),
        ("hair", "pear", ["hear", "pail", "hat"]), ("cake", "steak", ["cook", "sock", "stick"]),
        ("light", "write", ["lit", "wait", "list"]), ("juice", "moose", ["juicy", "mouse", "jump"]),
        ("snow", "toe", ["snore", "town", "snap"]),
    ]
    for w, a, ds in RHYME:
        must(PA, "rhyming", 30, f"Which word rhymes with “{w}”?", a, ds[:3],
             explain=f"“{w}” and “{a}” end with the same sound, even though they are spelled differently.")
    NOT_RHYME = [("hat", ["cat", "flat", "that"], "hit"), ("king", ["ring", "swing", "thing"], "kind"),
                 ("tree", ["three", "sea", "knee"], "true"), ("mop", ["top", "shop", "drop"], "map")]
    for w, rh, odd in NOT_RHYME:
        must(PA, "rhyming", 38, f"Three of these words rhyme with “{w}”. Which word does NOT rhyme?", odd, rh,
             explain=f"“{odd}” has a different middle sound, so it does not rhyme with “{w}”.")

    # Beginning sounds — first letter and first sound do not always match.
    BEGIN = [
        ("phone", "fish", ["pig", "horse", "pan"], "ph sounds like /f/."),
        ("city", "sun", ["cat", "kite", "tooth"], "c before i sounds like /s/."),
        ("knee", "nut", ["kite", "king", "egg"], "The k in knee is silent. It starts with /n/."),
        ("write", "rug", ["wet", "wagon", "tiger"], "The w in write is silent. It starts with /r/."),
        ("giant", "jam", ["goat", "gum", "game"], "g before i can sound like /j/."),
        ("cent", "sock", ["cup", "corn", "tent"], "c before e sounds like /s/."),
        ("photo", "feather", ["puppy", "potato", "horn"], "ph sounds like /f/."),
        ("knot", "nest", ["kick", "kid", "tent"], "The k is silent. Knot starts with /n/."),
        ("gym", "jet", ["gas", "gate", "yes"], "g before y sounds like /j/."),
        ("ball", "bat", ["doll", "pet", "tall"], "Both start with /b/."),
        ("shell", "shark", ["sell", "hill", "chip"], "Both start with /sh/."),
        ("chin", "cheese", ["shin", "cane", "hen"], "Both start with /ch/."),
    ]
    for w, a, ds, ex in BEGIN:
        must(PA, "beginning-sounds", 52, f"Which word begins with the same SOUND as “{w}”?", a, ds, explain=ex)

    END = [("laugh", "cuff", ["lamb", "hug", "lag"], "gh at the end of laugh sounds like /f/."),
           ("dog", "bag", ["dot", "dock", "door"], "Both end with /g/."), ("kiss", "bus", ["kit", "rose", "kick"], "Both end with /s/."),
           ("fox", "rocks", ["fog", "fish", "fork"], "x sounds like /ks/."), ("comb", "drum", ["cob", "crab", "cone"], "The b in comb is silent. It ends with /m/."),
           ("bath", "teeth", ["bat", "tent", "batch"], "Both end with /th/."), ("sing", "long", ["sin", "sink", "son"], "Both end with /ng/."),
           ("rich", "beach", ["rip", "dish", "rice"], "Both end with /ch/.")]
    for w, a, ds, ex in END:
        must(PA, "ending-sounds", 50, f"Which word ends with the same SOUND as “{w}”?", a, ds, explain=ex)

    MID = [("cup", "sun", ["cap", "cop", "cape"]), ("pin", "fit", ["pan", "pine", "pen"]), ("bed", "ten", ["bad", "bead", "bid"]),
           ("hop", "pot", ["hope", "hip", "hat"]), ("rake", "game", ["rack", "rock", "ram"]), ("feet", "bean", ["fat", "fit", "bend"]),
           ("boat", "rose", ["bat", "rod", "bot"]), ("kite", "time", ["kit", "tin", "kitten"])]
    for w, a, ds in MID:
        must(PA, "vowel-sounds", 55, f"Which word has the same MIDDLE sound as “{w}”?", a, ds,
             explain=f"Listen to the vowel in the middle. “{w}” and “{a}” share it.")

    SYL = [("butterfly", 3), ("elephant", 3), ("banana", 3), ("computer", 3), ("alligator", 4), ("watermelon", 4),
           ("caterpillar", 4), ("pencil", 2), ("rainbow", 2), ("helicopter", 4)]
    for w, n in SYL:
        must(PA, "syllables", 45 + n * 4, f"How many syllables (beats) are in the word “{w}”?", str(n),
             [str(x) for x in (n - 1, n + 1, n + 2)], explain=f"Clap it: {w} has {n} beats.")

    PHON = [("ship", 3, "sh-i-p — sh is ONE sound."), ("frog", 4, "f-r-o-g"), ("stop", 4, "s-t-o-p"),
            ("thumb", 3, "th-u-m — the b is silent."), ("sheep", 3, "sh-ee-p"), ("lamp", 4, "l-a-m-p"),
            ("cake", 3, "c-a-ke — the e is silent."), ("splash", 5, "s-p-l-a-sh")]
    for w, n, ex in PHON:
        must(PA, "phoneme-count", 62, f"How many SOUNDS (not letters) are in “{w}”?", str(n),
             [str(x) for x in sorted({n - 1, n + 1, n + 2, len(w)} - {n})][:3],
             explain=ex)

    MANIP = [("Say “cat.” Change the /k/ sound to /h/. What word do you get?", "hat", ["cap", "hit", "hot"]),
             ("Say “stop” without the /s/ sound. What word is left?", "top", ["sop", "pot", "spot"]),
             ("Say “clap” without the /k/ sound. What word is left?", "lap", ["cap", "clip", "slap"]),
             ("Say “pig.” Change the /i/ sound to /e/. What word do you get?", "peg", ["pug", "big", "pin"]),
             ("Say “ten.” Change the /n/ sound to /d/. What word do you get?", "Ted", ["tan", "den", "net"]),
             ("Put these sounds together: /f/ /r/ /o/ /g/. What word is it?", "frog", ["fog", "from", "flag"]),
             ("Put these sounds together: /sh/ /e/ /l/. What word is it?", "shell", ["sell", "shall", "chill"]),
             ("Say “smile” without the /s/ sound. What word is left?", "mile", ["sale", "mill", "slime"]),
             ("Say “bat.” Change the /b/ sound to /fl/. What word do you get?", "flat", ["fat", "flap", "blat"])]
    for st, a, ds in MANIP:
        must(PA, "phoneme-change", 68, st, a, ds, explain="Change only the sound you are told to change, then blend the word.")

    # ------------------------------------------------------------ PHONICS & WORD ANALYSIS (90)
    PIC = [("🐸", "frog", ["flag", "fog", "from"]), ("🦀", "crab", ["crib", "grab", "cram"]), ("🌽", "corn", ["cone", "horn", "coin"]),
           ("🐍", "snake", ["snack", "shake", "stake"]), ("🧀", "cheese", ["chase", "chess", "cheeks"]),
           ("🐢", "turtle", ["tunnel", "tickle", "purple"]), ("🌙", "moon", ["noon", "moan", "mood"]),
           ("⛵", "boat", ["boot", "coat", "bait"]), ("🐑", "sheep", ["ship", "shape", "sleep"]),
           ("🍞", "bread", ["braid", "beard", "bead"]), ("🧤", "gloves", ["globes", "glows", "loves"]),
           ("⭐", "star", ["stair", "scar", "stir"]), ("🐟", "fish", ["dish", "fist", "wish"]),
           ("🔑", "key", ["knee", "kit", "keep"]), ("🦆", "duck", ["dock", "deck", "dusk"]),
           ("🧹", "broom", ["bloom", "brim", "groom"]), ("🍇", "grapes", ["gaps", "grips", "drapes"]),
           ("🪁", "kite", ["kit", "bite", "kitten"]), ("🚀", "rocket", ["pocket", "socket", "racket"]),
           ("🦷", "tooth", ["truth", "booth", "tool"]), ("🐝", "bee", ["bean", "bed", "beg"]),
           ("🌧️", "rain", ["ran", "train", "rail"]), ("🦉", "owl", ["own", "bowl", "oil"]), ("🍰", "cake", ["cape", "cane", "cage"])]
    for e, a, ds in PIC:
        must(PH, "decode-words", 40, "Which word names the picture?", a, ds, emoji=e,
             explain=f"Read every letter: {'-'.join(a)}. The other words look alike but have different letters.")

    LONG = [("tree", "team", ["ten", "tent", "tin"]), ("cake", "rain", ["ran", "ram", "rack"]), ("night", "pie", ["pin", "pit", "pick"]),
            ("boat", "snow", ["sock", "son", "snack"]), ("cube", "glue", ["gum", "gull", "glum"]), ("day", "gate", ["get", "gas", "got"]),
            ("feet", "leaf", ["left", "lift", "loft"]), ("rope", "toad", ["tad", "tod", "ted"]), ("kite", "light", ["lit", "lot", "lid"]),
            ("mule", "flute", ["flat", "flit", "fluff"])]
    for w, a, ds in LONG:
        must(PH, "long-vowels", 62, f"Which word has the same long vowel sound as “{w}”?", a, ds,
             explain=f"Long vowels say their name. “{w}” and “{a}” share that sound, even with different spellings.")

    RC = [("car", "park", ["pack", "pick", "poke"]), ("bird", "turn", ["tan", "torn", "ten"]), ("cow", "house", ["horse", "hose", "has"]),
          ("boy", "coin", ["cone", "can", "corn"]), ("fork", "storm", ["stem", "star", "stack"]), ("moon", "spoon", ["spin", "span", "spun"])]
    for w, a, ds in RC:
        must(PH, "vowel-teams", 66, f"Which word has the same vowel sound as “{w}”?", a, ds,
             explain=f"“{w}” and “{a}” share the same vowel sound.")

    BLEND = [("Which word begins with the “bl” sound?", "block", ["belt", "lock", "bike"]),
             ("Which word begins with the “st” sound?", "stamp", ["sat", "tamp", "seat"]),
             ("Which word begins with the “gr” sound?", "green", ["gem", "rain", "garden"]),
             ("Which word ends with the “sh” sound?", "brush", ["bus", "brick", "much"]),
             ("Which word begins with the “th” sound?", "thumb", ["tub", "sum", "fun"]),
             ("Which word begins with the “ch” sound?", "chain", ["shine", "cane", "hand"]),
             ("Which word ends with the “nk” sound?", "pink", ["pin", "ping", "pick"]),
             ("Which word begins with the “sp” sound?", "spider", ["side", "pile", "sip"]),
             ("Which word ends with the “ck” sound?", "truck", ["true", "trunk", "trust"]),
             ("Which word begins with the “wh” sound?", "whale", ["wall", "hale", "tale"])]
    for st, a, ds in BLEND:
        must(PH, "blends-digraphs", 55, st, a, ds, explain="Listen for both letters working together at the start or end.")

    SILENT = [("kit", "kite"), ("cap", "cape"), ("hop", "hope"), ("tub", "tube"), ("pin", "pine"), ("not", "note")]
    for w, a in SILENT:
        ds = [w + "s", w + w[-1] + "y", w[:-1] + ("a" if w[-2] != "a" else "o") + w[-1]]
        must(PH, "silent-e", 58, f"Add an “e” to the end of “{w}.” What new word do you make?", a, ds,
             explain=f"Silent e makes the vowel say its name: {w} → {a}.")

    COMP = [("Which word is a compound word?", "rainbow", ["rabbit", "river", "rainy"]),
            ("Which word is a compound word?", "sunflower", ["sunny", "summer", "sundae"]),
            ("Which word is a compound word?", "backpack", ["backing", "basket", "packing"]),
            ("Which word is a compound word?", "goldfish", ["golden", "gopher", "garden"]),
            ("Which two words can be put together to make a compound word?", "pan + cake", ["pan + run", "cake + sing", "pan + blue"]),
            ("Which two words can be put together to make a compound word?", "star + fish", ["star + jump", "fish + red", "star + slow"]),
            ("Which two words can be put together to make a compound word?", "foot + ball", ["foot + sing", "ball + happy", "foot + quick"]),
            ("Which two words can be put together to make a compound word?", "snow + man", ["snow + eat", "man + green", "snow + loud"])]
    for st, a, ds in COMP:
        must(PH, "compound-words", 56, st, a, ds, explain="A compound word is two whole words joined together to make a new word.")

    AFFIX = [("What does “unlock” mean?", "to open a lock", ["to lock again", "to lock before", "a very big lock"]),
             ("What does “retell” mean?", "to tell again", ["to not tell", "to tell before", "one who tells"]),
             ("What does “careful” mean?", "full of care", ["without care", "care again", "not caring"]),
             ("What does “fearless” mean?", "without fear", ["full of fear", "fear again", "a little fear"]),
             ("What does “dislike” mean?", "to not like", ["to like a lot", "to like again", "to like first"]),
             ("What does “preheat” mean?", "to heat before", ["to heat again", "to not heat", "to heat too much"]),
             ("Which word means “a person who teaches”?", "teacher", ["teaching", "taught", "teaches"]),
             ("Which word means “the most tall”?", "tallest", ["taller", "tall", "talls"]),
             ("Which word means “more fast”?", "faster", ["fastest", "fasted", "fasting"]),
             ("What does “helpful” mean?", "giving help", ["needing help", "no help", "help again"]),
             ("What does “rewrite” mean?", "to write again", ["to write wrong", "to not write", "one who writes"]),
             ("What does “unhappy” mean?", "not happy", ["very happy", "happy again", "happy before"])]
    for st, a, ds in AFFIX:
        must(PH, "prefixes-suffixes", 72, st, a, ds,
             explain="un- and dis- mean not; re- means again; pre- means before; -ful means full of; -less means without; -er can mean a person who or more; -est means most.")

    CONTR = [("Which word is a short way to say “do not”?", "don't", ["doesn't", "didn't", "won't"]),
             ("Which word is a short way to say “she is”?", "she's", ["she'll", "she'd", "shes"]),
             ("Which word is a short way to say “I will”?", "I'll", ["I'm", "I've", "ill"]),
             ("Which word is a short way to say “they are”?", "they're", ["their", "there", "they'll"]),
             ("Which word is a short way to say “can not”?", "can't", ["cant'", "couldn't", "cannot't"]),
             ("Which word is a short way to say “it is”?", "it's", ["its", "it'll", "is't"]),
             ("Which word is a short way to say “we have”?", "we've", ["we're", "weave", "we'll"]),
             ("Which word is a short way to say “will not”?", "won't", ["wasn't", "wouldn't", "weren't"])]
    for st, a, ds in CONTR:
        must(PH, "contractions", 64, st, a, ds, explain="An apostrophe takes the place of the missing letters.")

    PLUR = [("Which word means more than one box?", "boxes", ["boxs", "boxies", "boxen"]),
            ("Which word means more than one baby?", "babies", ["babys", "babyes", "babied"]),
            ("Which word means more than one mouse?", "mice", ["mouses", "mices", "mousies"]),
            ("Which word means more than one child?", "children", ["childs", "childrens", "childes"]),
            ("Which word means more than one foot?", "feet", ["foots", "feets", "footes"]),
            ("Today I jump. Yesterday I ___.", "jumped", ["jumping", "jumps", "jumpt"]),
            ("Today I hop. Yesterday I ___.", "hopped", ["hoped", "hoping", "hopping"]),
            ("Today I run. Yesterday I ___.", "ran", ["runned", "runs", "running"])]
    for st, a, ds in PLUR:
        must(PH, "plurals-endings", 63, st, a, ds, explain="Some words change in special ways when we add endings or make them plural.")

    # ------------------------------------------------------------ PRINT CONCEPTS (25)
    CORR = [("the dog ran to the park", "The dog ran to the park."), ("my friend lives in miami", "My friend lives in Miami."),
            ("can we go outside", "Can we go outside?"), ("watch out for the bee", "Watch out for the bee!"),
            ("i like red apples", "I like red apples."), ("on monday we have art", "On Monday we have art."),
            ("where is my blue hat", "Where is my blue hat?"), ("sam and i played tag", "Sam and I played tag.")]
    for raw, good in CORR:
        body = good[:-1]
        end = good[-1]
        ds = [raw + ".", body + ("?" if end != "?" else "."), (body[0].lower() + body[1:]) + end]
        if len({good, *ds}) < 4:
            ds[2] = raw + "!"
        must(PC, "sentence-conventions", 55, "Which sentence is written correctly?", good, ds,
             explain="A sentence starts with a capital letter, names start with capitals, and it ends with . ? or !")
    COMPLETE = [("The big brown dog barked.", ["The big brown dog.", "Barked at the.", "Brown and big."]),
                ("My sister reads books.", ["My sister and.", "Reads books every.", "Books on the."]),
                ("The bird flew away.", ["The bird away.", "Flew away fast.", "Bird the flew."]),
                ("We ate lunch outside.", ["Lunch outside today.", "We and lunch.", "Ate outside the."])]
    for a, ds in COMPLETE:
        must(PC, "complete-sentences", 52, "Which is a complete sentence?", a, ds,
             explain="A complete sentence tells WHO (or what) and what they DO.")
    PUNCT = [("Where did you put my shoes", "?", "It asks something, so it needs a question mark."),
             ("Look out, the pot is hot", "!", "It shows strong feeling, so it needs an exclamation mark."),
             ("The cat is sleeping on the bed", ".", "It tells something, so it needs a period."),
             ("How many apples are in the bag", "?", "It asks something, so it needs a question mark."),
             ("Wow, that is a giant whale", "!", "It shows surprise, so it needs an exclamation mark."),
             ("Can we go to the park today", "?", "It asks something, so it needs a question mark."),
             ("My brother has a red bike", ".", "It tells something, so it needs a period."),
             ("Help, my kite is stuck in the tree", "!", "It shows strong feeling, so it needs an exclamation mark."),
             ("Who ate the last cookie", "?", "It asks something, so it needs a question mark."),
             ("We plant seeds in the spring", ".", "It tells something, so it needs a period."),
             ("Hooray, we won the game", "!", "It shows strong feeling, so it needs an exclamation mark."),
             ("Is it going to rain", "?", "It asks something, so it needs a question mark."),
             ("The sun sets in the west", ".", "It tells something, so it needs a period."),
             ("Ouch, I bumped my knee", "!", "It shows strong feeling, so it needs an exclamation mark."),
             ("Why is the sky blue", "?", "It asks something, so it needs a question mark.")]
    for s, a, ex in PUNCT:
        # The voice reads the sentence WITH its end mark so the child hears the
        # rising question, the excited exclamation, or the flat telling voice.
        must(PC, "end-punctuation", 50, "Which mark belongs at the end of this sentence?", f"{a}",
             [x for x in [".", "?", "!", ","] if x != a], problem=s, explain=ex,
             audio=f"Which mark belongs at the end of this sentence? Listen. {s}{a}")
    ABC = [(["apple", "bird", "cat", "dog"], ["bird", "apple", "dog", "cat"], ["cat", "dog", "apple", "bird"], ["apple", "cat", "bird", "dog"]),
           (["fish", "goat", "hen", "pig"], ["goat", "fish", "pig", "hen"], ["hen", "pig", "fish", "goat"], ["fish", "hen", "goat", "pig"]),
           (["sand", "seed", "ship", "sock"], ["seed", "sand", "sock", "ship"], ["sock", "ship", "seed", "sand"], ["sand", "ship", "seed", "sock"])]
    for good, *bads in ABC:
        must(PC, "abc-order", 64, "Which list is in ABC order?", ", ".join(good), [", ".join(b) for b in bads],
             explain="Look at the first letter. If the first letters match, look at the second letter.")
    must(PC, "abc-order", 60, "Which word comes FIRST in ABC order?", "monkey", ["zebra", "panda", "tiger"],
         explain="m comes before p, t, and z in the alphabet.")
    must(PC, "abc-order", 70, "Which word comes FIRST in ABC order?", "bread", ["brown", "bus", "bright"],
         explain="All start with b. Look at the next letters: bre comes before bri and bro, and br comes before bu.")
    CAPS = [("my dog spot likes to run.", "spot", ["dog", "likes", "run"]), ("we went to texas in july.", "texas", ["went", "in", "we"]),
            ("tomorrow we will visit miami.", "miami", ["we", "will", "visit"])]
    for s, a, ds in CAPS:
        must(PC, "capitalization", 58, "Which word in the sentence should start with a capital letter, but is NOT the first word?",
             a, ds, problem=s, explain="Names of people, pets, places, days, and months start with capital letters.")

    # ------------------------------------------------------------ FLUENCY (40)
    SIGHT = [("because", ["before", "became", "behind"]), ("friend", ["fried", "front", "find"]), ("would", ["could", "world", "wood"]),
             ("their", ["there", "three", "they"]), ("thought", ["through", "though", "taught"]), ("again", ["against", "gain", "agree"]),
             ("people", ["purple", "pebble", "puddle"]), ("where", ["were", "wear", "when"]), ("does", ["goes", "dose", "dogs"]),
             ("every", ["very", "ever", "even"]), ("know", ["now", "known", "knew"]), ("early", ["eagle", "really", "easily"]),
             ("around", ["round", "arrow", "found"]), ("young", ["your", "yarn", "yummy"]), ("laugh", ["light", "large", "lunch"]),
             ("enough", ["eight", "engine", "rough"]), ("answer", ["another", "animal", "ask"]), ("country", ["county", "counted", "carry"]),
             ("though", ["through", "tough", "those"]), ("toward", ["tower", "today", "towel"]), ("island", ["is", "inside", "lizard"]),
             ("watch", ["witch", "match", "wash"]), ("special", ["speech", "spoil", "spinach"]), ("beautiful", ["beauty", "bottle", "built"]),
             ("different", ["difficult", "dinner", "delivered"])]
    for w, ds in SIGHT:
        d = 50 if len(w) <= 5 else 66
        must(FL, "sight-words", d, "Listen. Which word do you hear?", w, ds,
             audio=f"Listen. Which word do you hear? {w}. One more time: {w}.", audio_required=True,
             explain=f"The word was “{w}.” The others look similar, so read every letter.")
    CLOZE = [("Last night, the dog ___ under the table.", "slept", ["sleep", "sleeps", "sleeping"]),
             ("Tomorrow we ___ go to the beach.", "will", ["went", "was", "did"]),
             ("The two cats ___ playing with yarn.", "are", ["is", "was", "be"]),
             ("She ___ her bike to school every day.", "rides", ["ride", "rided", "riding"]),
             ("The children ___ their hands before lunch.", "washed", ["washing", "washs", "washes"]),
             ("I can't find my shoe. Have you seen ___?", "it", ["them", "they", "us"]),
             ("Mia and Leo built a fort. ___ worked all morning.", "They", ["She", "He", "It"]),
             ("The baby bird is too small ___ fly.", "to", ["too", "two", "so"]),
             ("We picked apples, ___ we made a pie.", "and", ["but", "or", "because"]),
             ("I wanted to play outside, ___ it was raining.", "but", ["and", "so", "or"]),
             ("He was hungry, ___ he ate a sandwich.", "so", ["but", "or", "if"]),
             ("This box is heavy. That box is even ___.", "heavier", ["heavy", "heaviest", "more heavy"]),
             ("Of all the kids, Rosa is the ___ runner.", "fastest", ["faster", "fast", "most fast"]),
             ("There are many ___ in the pond.", "fish", ["fishs", "fished", "fishy"]),
             ("Yesterday, Omar ___ a big fish at the lake.", "caught", ["catched", "catches", "catch"])]
    for st, a, ds in CLOZE:
        must(FL, "sentence-completion", 60, "Which word best completes the sentence?", a, ds, problem=st,
             explain="Read the whole sentence. Time words (yesterday, tomorrow) and naming words tell you which form fits.")

    # ------------------------------------------------------------ FINDING MEANING / VOCABULARY (130)
    SYN = [("enormous", "huge", ["tiny", "noisy", "early"]), ("tiny", "little", ["large", "loud", "tall"]), ("rapid", "fast", ["slow", "rough", "wet"]),
           ("glad", "happy", ["angry", "sleepy", "sad"]), ("chilly", "cold", ["hot", "dry", "silly"]), ("damp", "a little wet", ["very dry", "very hot", "bumpy"]),
           ("shout", "yell", ["whisper", "sing", "sleep"]), ("gaze", "look", ["run", "talk", "eat"]), ("begin", "start", ["finish", "stop", "lose"]),
           ("silent", "quiet", ["loud", "bright", "quick"]), ("simple", "easy", ["hard", "heavy", "happy"]), ("brave", "not afraid", ["very scared", "very tired", "very hungry"]),
           ("toss", "throw", ["catch", "hold", "kick"]), ("weary", "tired", ["awake", "excited", "angry"]), ("giggle", "laugh", ["cry", "frown", "yawn"]),
           ("present", "gift", ["past", "game", "party"]), ("grin", "smile", ["frown", "sneeze", "shout"]), ("stroll", "walk slowly", ["run fast", "jump high", "swim far"]),
           ("tidy", "neat", ["messy", "dirty", "noisy"]), ("drowsy", "sleepy", ["wide awake", "grumpy", "hungry"]), ("furious", "very angry", ["very calm", "a little sad", "very happy"]),
           ("soggy", "very wet", ["very dry", "very old", "very soft"]), ("timid", "shy", ["bold", "loud", "mean"]), ("vanish", "disappear", ["appear", "arrive", "grow"]),
           ("ancient", "very old", ["brand new", "very fast", "very small"])]
    for w, a, ds in SYN:
        d = 52 if w in ("tiny", "glad", "shout", "begin", "chilly", "toss", "grin", "present") else 70
        must(VO, "synonyms", d, f"Which word or phrase means about the SAME as “{w}”?", a, ds, explain=f"“{w}” means {a}.")

    ANT = [("hot", "cold", ["warm", "sunny", "spicy"]), ("empty", "full", ["open", "clean", "light"]), ("noisy", "quiet", ["loud", "busy", "happy"]),
           ("asleep", "awake", ["tired", "dreaming", "resting"]), ("arrive", "leave", ["come", "reach", "visit"]), ("wild", "tame", ["fierce", "free", "big"]),
           ("rough", "smooth", ["bumpy", "hard", "sharp"]), ("ancient", "modern", ["old", "broken", "tall"]), ("narrow", "wide", ["thin", "long", "short"]),
           ("float", "sink", ["swim", "drift", "splash"]), ("borrow", "lend", ["take", "keep", "buy"]), ("shallow", "deep", ["wet", "low", "cold"]),
           ("dull", "shiny", ["dim", "plain", "gray"]), ("frown", "smile", ["pout", "cry", "glare"]), ("cheap", "costly", ["cheerful", "free", "low"]),
           ("difficult", "easy", ["hard", "tough", "long"]), ("forget", "remember", ["lose", "ignore", "think"]), ("never", "always", ["not", "nothing", "rarely"]),
           ("whisper", "shout", ["mumble", "hum", "murmur"]), ("before", "after", ["first", "early", "beside"])]
    for w, a, ds in ANT:
        d = 45 if w in ("hot", "empty", "asleep", "before", "frown") else 66
        must(VO, "antonyms", d, f"Which word means the OPPOSITE of “{w}”?", a, ds, explain=f"The opposite of “{w}” is “{a}.”")

    CTX = [
        ("The kitten was so drowsy that it curled up and closed its eyes.", "drowsy", "sleepy", ["hungry", "playful", "scared"], "curled up and closed its eyes"),
        ("The path was so narrow that only one person could walk on it at a time.", "narrow", "not wide", ["very long", "very muddy", "very steep"], "only one person could fit"),
        ("Leo was famished after the long hike, so he ate three sandwiches.", "famished", "very hungry", ["very tired", "very lost", "very cold"], "he ate three sandwiches"),
        ("The ice on the sidewalk was slick, and Ava slipped and fell.", "slick", "slippery", ["bumpy", "sticky", "warm"], "she slipped"),
        ("The old bridge was fragile, so only one car could cross it at a time.", "fragile", "easy to break", ["very new", "very wide", "very pretty"], "only one car at a time"),
        ("Nia was so elated when she won the race that she jumped up and down.", "elated", "very happy", ["very sad", "very sleepy", "very nervous"], "she jumped up and down"),
        ("The puppy was timid and hid behind the couch when guests came.", "timid", "shy", ["brave", "loud", "hungry"], "it hid when guests came"),
        ("We had to wait for the paint to dry, so we could not touch the moist wall.", "moist", "a little wet", ["very hot", "very rough", "very dirty"], "the paint was still drying"),
        ("The giant whale was so immense it was longer than a school bus.", "immense", "very big", ["very fast", "very loud", "very old"], "longer than a school bus"),
        ("Omar was frightened by the loud thunder and hid under his blanket.", "frightened", "scared", ["excited", "bored", "proud"], "he hid under his blanket"),
        ("The milk had spoiled. It smelled sour and we had to throw it away.", "spoiled", "gone bad", ["frozen", "spilled", "fresh"], "it smelled sour and was thrown away"),
        ("The garden was vibrant, full of bright red, yellow, and purple flowers.", "vibrant", "bright and full of color", ["dry, brown, and dying", "dark and very gloomy", "small and totally empty"], "bright colors"),
        ("After running all day, the dog was exhausted and slept for hours.", "exhausted", "very tired", ["very hungry", "very happy", "very dirty"], "slept for hours"),
        ("Please be cautious when you cross the street. Look both ways first.", "cautious", "careful", ["quick", "noisy", "silly"], "look both ways"),
        ("The room was dim, so Ruby turned on a lamp to see her book.", "dim", "not bright", ["very warm", "very messy", "very large"], "she needed a lamp"),
        ("Max was curious about the box, so he opened it to see what was inside.", "curious", "wanting to know", ["feeling afraid", "feeling sleepy", "feeling angry"], "he wanted to see inside"),
        ("The juice was delicious, so Lily asked for another glass.", "delicious", "tasting very good", ["tasting very sour", "feeling very cold", "smelling very old"], "she wanted more"),
        ("The crowd at the game was enormous. There were people everywhere!", "enormous", "very big", ["very quiet", "very small", "very far"], "people everywhere"),
        ("The thief tried to conceal the stolen ring in his pocket.", "conceal", "hide", ["show", "sell", "clean"], "putting it in a pocket"),
        ("Eli felt anxious before his first swim lesson, and his tummy felt funny.", "anxious", "worried", ["calm", "proud", "silly"], "his tummy felt funny"),
        ("The desert is arid. It hardly ever rains there.", "arid", "very dry", ["very wet", "very cold", "very green"], "it hardly ever rains"),
        ("The kind boy decided to assist his grandma by carrying her bags.", "assist", "help", ["follow", "visit", "call"], "carrying her bags"),
        ("The baby was content after her bottle and smiled quietly.", "content", "happy and calm", ["upset and loud", "hungry and tired", "scared and alone"], "she smiled quietly"),
        ("The story was hilarious. Everyone laughed until they cried.", "hilarious", "very funny", ["very sad", "very long", "very scary"], "everyone laughed"),
        ("The kids had to sprint to catch the bus before it drove away.", "sprint", "run very fast", ["walk slowly", "sit down", "wave"], "catch the bus before it left"),
        ("The ground was barren. No plants or trees grew there.", "barren", "with nothing growing", ["full of flowers", "covered in water", "very muddy"], "no plants grew"),
        ("Zara's answer was accurate, so the teacher put a check mark on it.", "accurate", "correct", ["messy", "late", "short"], "she got a check mark"),
        ("The stars seemed to glimmer, shining and twinkling in the dark sky.", "glimmer", "shine softly", ["fall down", "make noise", "go away"], "shining and twinkling"),
        ("The squirrel will gather nuts in the fall and save them for winter.", "gather", "collect", ["drop", "eat", "plant"], "save them for winter"),
        ("Kai was reluctant to jump into the cold pool, so he waited a long time.", "reluctant", "not wanting to", ["very eager", "very good at", "very fast"], "he waited a long time"),
    ]
    for sent, w, a, ds, clue in CTX:
        must(VO, "context-clues", 74, f"What does “{w}” mean in this sentence?", a, ds, problem=sent,
             explain=f"Clue: {clue}. So “{w}” means {a}.")

    MULTI = [
        ("bark", "The dog's bark was very loud.", "The puppy let out a happy bark.", ["The bark on the tree was rough.", "We peeled bark off a log.", "Moss grew on the bark."]),
        ("bat", "The bat flew out of the cave at night.", "A bat hung upside down in the barn.", ["Leo swung the bat and hit the ball.", "Bring your bat to practice.", "The bat cracked in half."]),
        ("ring", "She wore a gold ring on her finger.", "Grandma's ring had a red stone.", ["I heard the phone ring.", "Ring the bell for lunch.", "The bells ring at noon."]),
        ("fall", "Leaves change color in the fall.", "We pick apples every fall.", ["Be careful not to fall.", "Did you see the vase fall?", "Snow will fall tonight."]),
        ("light", "The bag was so light I could lift it with one finger.", "A feather is very light.", ["Turn on the light, please.", "The light was too bright.", "The light in the hall went out."]),
        ("park", "We played on the swings at the park.", "The park has a big slide.", ["Dad will park the car.", "You can park here.", "Where should we park?"]),
        ("trunk", "The elephant lifted water with its trunk.", "An elephant's trunk is like a long nose.", ["Put the bags in the car trunk.", "The tree trunk was wide.", "Grandpa keeps old toys in a trunk."]),
        ("bank", "We sat on the bank of the river.", "Frogs hopped along the muddy bank.", ["Mom put money in the bank.", "The bank opens at nine.", "My piggy bank is full."]),
        ("wave", "A big wave crashed on the beach.", "The wave knocked over my sandcastle.", ["Wave goodbye to Grandma at the door.", "Wave your flag high at the parade.", "She gave a friendly wave from the bus."]),
        ("duck", "Duck! The ball is coming toward you!", "Duck under the low branch.", ["A duck swam in the pond.", "The duck quacked loudly.", "We fed the duck bread."]),
        ("watch", "Let's watch the fireworks tonight.", "We like to watch birds at the feeder.", ["She checked her watch before the show.", "My new watch tells time in the dark.", "His watch is broken and needs a battery."]),
        ("kind", "It was kind of you to share your snack.", "The kind boy helped me up.", ["What kind of dog is that?", "This kind of apple is sweet.", "Which kind do you want?"]),
    ]
    for w, base, ans, ds in MULTI:
        must(VO, "multiple-meaning-words", 78, f"In which sentence does “{w}” mean the same thing as in this sentence?", ans, ds, problem=base,
             explain=f"“{w}” has more than one meaning. Use the other words in the sentence to decide which meaning fits.")

    ODD = [(["robin", "eagle", "sparrow"], "salmon", "The others are birds. A salmon is a fish."),
           (["carrot", "potato", "onion"], "banana", "The others are vegetables. A banana is a fruit."),
           (["hammer", "saw", "wrench"], "pillow", "The others are tools."),
           (["January", "March", "July"], "Tuesday", "The others are months. Tuesday is a day."),
           (["piano", "drum", "violin"], "ladder", "The others are musical instruments."),
           (["whale", "shark", "octopus"], "camel", "The others live in the ocean."),
           (["circle", "square", "triangle"], "purple", "The others are shapes. Purple is a color."),
           (["happy", "glad", "cheerful"], "grumpy", "The others all mean feeling good."),
           (["bus", "train", "airplane"], "kitchen", "The others are ways to travel."),
           (["doctor", "farmer", "teacher"], "garden", "The others are jobs people have."),
           (["ant", "beetle", "ladybug"], "spider", "The others are insects (6 legs). A spider has 8 legs."),
           (["sunny", "rainy", "windy"], "sleepy", "The others describe weather."),
           (["nose", "elbow", "knee"], "sock", "The others are body parts."),
           (["ruby", "gold", "diamond"], "paper", "The others are treasures that cost a lot."),
           (["frog", "toad", "salamander"], "lizard", "The others are amphibians. A lizard is a reptile.")]
    for grp, odd, ex in ODD:
        d = 74 if odd in ("spider", "lizard", "ruby") else 58
        must(VO, "word-categories", d, "Which word does NOT belong with the others?", odd, grp, explain=ex)

    SHADE = [("Which word means the MOST hungry?", "starving", ["hungry", "snacky", "full"]),
             ("Which word means the MOST cold?", "freezing", ["cool", "chilly", "warm"]),
             ("Which word means the MOST happy?", "overjoyed", ["glad", "okay", "pleased"]),
             ("Which word shows the LOUDEST sound?", "roar", ["whisper", "hum", "murmur"]),
             ("Which word means walking the SLOWEST?", "crawl", ["jog", "dash", "march"]),
             ("Which word means the BIGGEST?", "gigantic", ["big", "large", "medium"]),
             ("Which word means the MOST tired?", "exhausted", ["sleepy", "drowsy", "rested"]),
             ("Which word means the MOST angry?", "furious", ["annoyed", "upset", "calm"])]
    for st, a, ds in SHADE:
        must(VO, "shades-of-meaning", 68, st, a, ds, explain="These words are related, but some are stronger than others.")

    ANAL = [("Hot is to cold as up is to ___.", "down", ["high", "over", "top"]),
            ("Bird is to nest as bee is to ___.", "hive", ["honey", "flower", "sting"]),
            ("Puppy is to dog as kitten is to ___.", "cat", ["mouse", "milk", "yarn"]),
            ("Hand is to glove as foot is to ___.", "sock", ["toe", "leg", "walk"]),
            ("Fish is to swim as bird is to ___.", "fly", ["feather", "tree", "sing"]),
            ("Day is to night as summer is to ___.", "winter", ["hot", "sun", "spring"]),
            ("Pen is to write as scissors are to ___.", "cut", ["paper", "sharp", "draw"]),
            ("Cow is to calf as horse is to ___.", "foal", ["barn", "hay", "pony"]),
            ("Book is to read as song is to ___.", "sing", ["music", "radio", "write"]),
            ("Big is to bigger as small is to ___.", "smaller", ["smallest", "tiny", "little"])]
    for st, a, ds in ANAL:
        must(VO, "word-relationships", 76, st, a, ds, explain="Find how the first two words go together. The second pair must go together the same way.")

    PV = [("🌋", "volcano", ["mountain", "island", "canyon"]), ("🏝️", "island", ["desert", "volcano", "peninsula"]),
          ("🧭", "compass", ["clock", "map", "telescope"]), ("🔭", "telescope", ["microscope", "camera", "compass"]),
          ("🌪️", "tornado", ["hurricane", "rainbow", "blizzard"]), ("🏰", "castle", ["cabin", "barn", "tent"]),
          ("🧲", "magnet", ["battery", "anchor", "hook"]), ("⚓", "anchor", ["hook", "magnet", "sail"]),
          ("🛶", "canoe", ["sailboat", "submarine", "raft"]), ("🪜", "ladder", ["bridge", "fence", "stairs"])]
    for e, a, ds in PV:
        must(VO, "picture-vocabulary", 48, "Which word names the picture?", a, ds, emoji=e,
             explain=f"This is a {a}.")

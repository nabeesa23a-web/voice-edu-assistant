import wikipedia
import datetime
import random
import time

# ── Direct answers ─────────────────────────────────────────
DIRECT_ANSWERS = {
    "capital of tamil nadu": "The capital of Tamil Nadu is Chennai.",
    "capital of india": "The capital of India is New Delhi.",
    "capital of maharashtra": "The capital of Maharashtra is Mumbai.",
    "capital of kerala": "The capital of Kerala is Thiruvananthapuram.",
    "capital of karnataka": "The capital of Karnataka is Bengaluru.",
    "capital of andhra pradesh": "The capital of Andhra Pradesh is Amaravati.",
    "capital of telangana": "The capital of Telangana is Hyderabad.",
    "capital of rajasthan": "The capital of Rajasthan is Jaipur.",
    "capital of gujarat": "The capital of Gujarat is Gandhinagar.",
    "capital of punjab": "The capital of Punjab is Chandigarh.",
    "capital of west bengal": "The capital of West Bengal is Kolkata.",
    "capital of uttar pradesh": "The capital of Uttar Pradesh is Lucknow.",
    "capital of bihar": "The capital of Bihar is Patna.",
    "capital of odisha": "The capital of Odisha is Bhubaneswar.",
    "capital of assam": "The capital of Assam is Dispur.",
    "capital of goa": "The capital of Goa is Panaji.",
    "capital of usa": "The capital of the USA is Washington D.C.",
    "capital of uk": "The capital of the United Kingdom is London.",
    "capital of france": "The capital of France is Paris.",
    "capital of germany": "The capital of Germany is Berlin.",
    "capital of japan": "The capital of Japan is Tokyo.",
    "capital of china": "The capital of China is Beijing.",
    "capital of russia": "The capital of Russia is Moscow.",
    "capital of australia": "The capital of Australia is Canberra.",
    "president of india": "The President of India is Droupadi Murmu.",
    "prime minister of india": "The Prime Minister of India is Narendra Modi.",
    "national bird": "The national bird of India is the Peacock.",
    "national animal": "The national animal of India is the Bengal Tiger.",
    "national flower": "The national flower of India is the Lotus.",
    "national fruit": "The national fruit of India is the Mango.",
    "national sport": "The national sport of India is Hockey.",
    "national tree": "The national tree of India is the Banyan tree.",
    "national anthem": "The national anthem of India is Jana Gana Mana.",
    "how many planets": "There are 8 planets in our solar system.",
    "largest planet": "The largest planet is Jupiter.",
    "smallest planet": "The smallest planet is Mercury.",
    "speed of light": "The speed of light is 3 lakh kilometres per second.",
    "water formula": "The chemical formula of water is H2O.",
    "boiling point of water": "The boiling point of water is 100 degrees Celsius.",
    "freezing point of water": "The freezing point of water is 0 degrees Celsius.",
    "photosynthesis": "Photosynthesis is the process by which plants make food using sunlight, water and carbon dioxide.",
    "gravity": "Gravity is the force that pulls objects towards the Earth.",
    "how many bones": "The human body has 206 bones.",
    "mount everest": "Mount Everest is the highest mountain in the world at 8849 metres.",
    "longest river": "The longest river in the world is the Nile.",
    "longest river in india": "The longest river in India is the Ganga.",
    "largest ocean": "The largest ocean is the Pacific Ocean.",
    "largest country": "The largest country in the world is Russia.",
    "smallest country": "The smallest country in the world is Vatican City.",
    "independence day": "India's Independence Day is on August 15, 1947.",
    "republic day": "India's Republic Day is on January 26.",
    "father of nation": "The Father of the Nation of India is Mahatma Gandhi.",
    "first president of india": "The first President of India was Dr. Rajendra Prasad.",
    "first prime minister of india": "The first Prime Minister of India was Jawaharlal Nehru.",
    "value of pi": "The value of pi is 3.14159.",
    "marina beach": "Marina Beach in Chennai is the longest beach in India.",
}

# ── Time and date ──────────────────────────────────────────
def get_time_answer(question):
    if any(word in question for word in ["time", "what time", "current time", "time now"]):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}"
    if any(word in question for word in ["date", "today", "what day", "which day"]):
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}"
    return None

# ── Wikipedia search ───────────────────────────────────────
def wikipedia_search(query):
    try:
        wikipedia.set_lang("en")
        try:
            summary = wikipedia.summary(query, sentences=2, auto_suggest=True)
            if summary:
                first = summary.split(".")[0].strip()
                if len(first) > 10:
                    return first + "."
        except Exception:
            pass
        results = wikipedia.search(query, results=3)
        if not results:
            return None
        for result in results:
            try:
                summary = wikipedia.summary(result, sentences=2, auto_suggest=False)
                first = summary.split(".")[0].strip()
                if len(first) > 10:
                    return first + "."
            except Exception:
                continue
        return None
    except wikipedia.exceptions.DisambiguationError as e:
        try:
            summary = wikipedia.summary(e.options[0], sentences=1)
            return summary.split(".")[0].strip() + "."
        except:
            return None
    except Exception as e:
        print(f"Wikipedia error: {e}")
        return None

# ── Main answer function ───────────────────────────────────
def get_answer(question):
    question = question.lower().strip()
    time_answer = get_time_answer(question)
    if time_answer:
        return time_answer
    for key, value in DIRECT_ANSWERS.items():
        if key in question:
            return value
    clean = question
    for word in ["what is", "who is", "what are", "tell me about",
                 "explain", "what was", "where is", "when is",
                 "how is", "why is", "which is"]:
        clean = clean.replace(word, "")
    clean = clean.strip()
    print(f"Wikipedia search: {clean}")
    answer = wikipedia_search(clean)
    if answer:
        return answer
    return "I am not sure about that. Please ask your teacher or try a different question."

# ── Quiz question bank — subject + difficulty ──────────────
QUIZ_BANK = {

    "physics": {
        "simple": [
            {"q": "What is the unit of force?", "a": ["newton"], "explanation": "The unit of force is Newton, named after Sir Isaac Newton who discovered the laws of motion."},
            {"q": "What pulls objects towards the Earth?", "a": ["gravity"], "explanation": "Gravity is the force that pulls objects towards the Earth. It keeps us on the ground."},
            {"q": "What is the unit of energy?", "a": ["joule"], "explanation": "The unit of energy is Joule, named after James Prescott Joule."},
            {"q": "What is the unit of power?", "a": ["watt"], "explanation": "The unit of power is Watt, named after James Watt who improved the steam engine."},
            {"q": "What is the boiling point of water?", "a": ["100", "hundred"], "explanation": "Water boils at 100 degrees Celsius at standard atmospheric pressure."},
            {"q": "What is light?", "a": ["energy", "electromagnetic"], "explanation": "Light is a form of electromagnetic energy that travels in waves at very high speed."},
            {"q": "What is sound?", "a": ["vibration", "wave"], "explanation": "Sound is a form of energy produced by vibrations that travel through air as waves."},
            {"q": "What is the freezing point of water?", "a": ["zero", "0"], "explanation": "Water freezes at 0 degrees Celsius. Below this temperature water becomes ice."},
        ],
        "moderate": [
            {"q": "What is the unit of electric current?", "a": ["ampere", "amp"], "explanation": "The unit of electric current is Ampere, named after Andre Marie Ampere."},
            {"q": "What is the unit of pressure?", "a": ["pascal"], "explanation": "The unit of pressure is Pascal, named after Blaise Pascal."},
            {"q": "What is the unit of resistance?", "a": ["ohm"], "explanation": "The unit of electrical resistance is Ohm, named after Georg Simon Ohm."},
            {"q": "What is Newton's first law called?", "a": ["inertia", "law of inertia"], "explanation": "Newton's first law is the law of inertia. An object at rest stays at rest unless acted upon by an external force."},
            {"q": "What is the SI unit of temperature?", "a": ["kelvin"], "explanation": "The SI unit of temperature is Kelvin. Zero Kelvin is absolute zero, the coldest possible temperature."},
            {"q": "What type of lens is used in a magnifying glass?", "a": ["convex"], "explanation": "A convex lens is used in a magnifying glass. It converges light rays and makes objects appear larger."},
            {"q": "What is the unit of frequency?", "a": ["hertz", "hz"], "explanation": "The unit of frequency is Hertz. It measures the number of cycles per second."},
            {"q": "What is reflection of light?", "a": ["bouncing", "reflection"], "explanation": "Reflection is when light bounces off a surface. Mirrors work on the principle of reflection."},
        ],
        "hard": [
            {"q": "What is the speed of light?", "a": ["3 lakh", "300000", "three lakh"], "explanation": "The speed of light is 3 lakh kilometres per second. Nothing travels faster than light."},
            {"q": "What is Ohm's law?", "a": ["voltage", "current", "resistance", "v equals ir"], "explanation": "Ohm's law states that voltage equals current multiplied by resistance. V equals I times R."},
            {"q": "What is the principle of a transformer?", "a": ["electromagnetic induction", "induction"], "explanation": "A transformer works on the principle of electromagnetic induction discovered by Michael Faraday."},
            {"q": "What is the formula for kinetic energy?", "a": ["half mv squared", "half mass velocity"], "explanation": "Kinetic energy is half times mass times velocity squared. KE equals half mv squared."},
            {"q": "What is the refractive index?", "a": ["speed of light", "ratio"], "explanation": "Refractive index is the ratio of speed of light in vacuum to speed of light in a medium."},
            {"q": "What is nuclear fission?", "a": ["splitting", "atom splits"], "explanation": "Nuclear fission is the process of splitting a heavy atomic nucleus into smaller nuclei releasing large amounts of energy."},
            {"q": "What is the Doppler effect?", "a": ["frequency change", "sound change"], "explanation": "The Doppler effect is the change in frequency of a wave as its source moves relative to the observer."},
            {"q": "What is terminal velocity?", "a": ["constant velocity", "maximum speed"], "explanation": "Terminal velocity is the maximum constant speed an object reaches when the drag force equals the gravitational force."},
        ],
    },

    "chemistry": {
        "simple": [
            {"q": "What is the chemical formula of water?", "a": ["h2o"], "explanation": "Water is made of two hydrogen and one oxygen atom. Its formula is H2O."},
            {"q": "What is the most abundant gas in air?", "a": ["nitrogen"], "explanation": "Nitrogen makes up about 78 percent of the air we breathe."},
            {"q": "What is the symbol of gold?", "a": ["au"], "explanation": "The symbol of gold is Au from the Latin word Aurum."},
            {"q": "What is the symbol of iron?", "a": ["fe"], "explanation": "The symbol of iron is Fe from the Latin word Ferrum."},
            {"q": "What is the hardest natural substance?", "a": ["diamond"], "explanation": "Diamond is the hardest natural substance. It is made of pure carbon atoms."},
            {"q": "What gas do we breathe in?", "a": ["oxygen"], "explanation": "We breathe in oxygen. It is essential for survival and makes up 21 percent of air."},
            {"q": "What gas do plants absorb?", "a": ["carbon dioxide", "co2"], "explanation": "Plants absorb carbon dioxide during photosynthesis and release oxygen."},
            {"q": "What is the chemical formula of common salt?", "a": ["nacl"], "explanation": "Common salt is Sodium Chloride. Its formula is NaCl."},
        ],
        "moderate": [
            {"q": "What is the pH of pure water?", "a": ["7", "seven"], "explanation": "Pure water has a pH of 7 which is neutral. Below 7 is acidic and above 7 is basic."},
            {"q": "What is the symbol of sodium?", "a": ["na"], "explanation": "The symbol of sodium is Na from the Latin word Natrium."},
            {"q": "What is the chemical formula of carbon dioxide?", "a": ["co2"], "explanation": "Carbon dioxide has one carbon and two oxygen atoms. Its formula is CO2."},
            {"q": "What is the atomic number of hydrogen?", "a": ["1", "one"], "explanation": "Hydrogen has atomic number 1. It is the lightest element in the universe."},
            {"q": "What is an acid?", "a": ["ph less than 7", "hydrogen ions", "sour"], "explanation": "An acid is a substance with pH less than 7. Acids produce hydrogen ions in water and taste sour."},
            {"q": "What is a base?", "a": ["ph greater than 7", "hydroxide", "bitter"], "explanation": "A base is a substance with pH greater than 7. Bases produce hydroxide ions and taste bitter."},
            {"q": "What is the formula of glucose?", "a": ["c6h12o6"], "explanation": "The chemical formula of glucose is C6H12O6. It is the primary source of energy for living cells."},
            {"q": "What is rusting?", "a": ["oxidation", "iron oxide"], "explanation": "Rusting is the oxidation of iron in presence of water and oxygen to form iron oxide."},
        ],
        "hard": [
            {"q": "What is Avogadro's number?", "a": ["6.022", "6.023", "avogadro"], "explanation": "Avogadro's number is 6.022 times 10 to the power 23. It is the number of particles in one mole of a substance."},
            {"q": "What is valency?", "a": ["combining capacity", "electrons"], "explanation": "Valency is the combining capacity of an element. It is determined by the number of electrons in the outermost shell."},
            {"q": "What is an isotope?", "a": ["same element different mass", "same atomic number"], "explanation": "Isotopes are atoms of the same element with the same atomic number but different mass numbers."},
            {"q": "What is the formula of sulphuric acid?", "a": ["h2so4"], "explanation": "The formula of sulphuric acid is H2SO4. It is a strong acid used in batteries and industries."},
            {"q": "What is electrolysis?", "a": ["electric current", "decomposition"], "explanation": "Electrolysis is the process of decomposing a compound using electric current passed through its solution."},
            {"q": "What is a catalyst?", "a": ["increases reaction rate", "speeds up"], "explanation": "A catalyst is a substance that increases the rate of a chemical reaction without being consumed in the process."},
            {"q": "What is the formula of ammonia?", "a": ["nh3"], "explanation": "The formula of ammonia is NH3. It has one nitrogen and three hydrogen atoms."},
            {"q": "What is an alloy?", "a": ["mixture of metals"], "explanation": "An alloy is a mixture of two or more metals. For example steel is an alloy of iron and carbon."},
        ],
    },

    "biology": {
        "simple": [
            {"q": "What is the basic unit of life?", "a": ["cell"], "explanation": "The cell is the basic unit of life. All living organisms are made of one or more cells."},
            {"q": "What process do plants use to make food?", "a": ["photosynthesis"], "explanation": "Plants make food through photosynthesis using sunlight, water and carbon dioxide."},
            {"q": "How many bones does the human body have?", "a": ["206", "two hundred six"], "explanation": "The adult human body has 206 bones. Babies are born with about 270 bones that fuse as they grow."},
            {"q": "What is the largest organ of the human body?", "a": ["skin"], "explanation": "The skin is the largest organ. It covers and protects the entire body."},
            {"q": "What do plants need to make food?", "a": ["sunlight", "water", "carbon dioxide"], "explanation": "Plants need sunlight, water and carbon dioxide to make food through photosynthesis."},
            {"q": "What gas do we breathe out?", "a": ["carbon dioxide"], "explanation": "We breathe out carbon dioxide. It is a waste product of cellular respiration."},
            {"q": "How many chambers does the human heart have?", "a": ["four", "4"], "explanation": "The human heart has 4 chambers — two atria and two ventricles that pump blood."},
            {"q": "What is the powerhouse of the cell?", "a": ["mitochondria"], "explanation": "Mitochondria is the powerhouse of the cell. It produces energy in the form of ATP."},
        ],
        "moderate": [
            {"q": "What carries oxygen in the blood?", "a": ["red blood cells", "haemoglobin"], "explanation": "Red blood cells carry oxygen using haemoglobin which gives blood its red color."},
            {"q": "How many chromosomes does a human cell have?", "a": ["46", "forty six"], "explanation": "A human cell has 46 chromosomes arranged in 23 pairs carrying genetic information."},
            {"q": "What is the full form of DNA?", "a": ["deoxyribonucleic acid"], "explanation": "DNA stands for Deoxyribonucleic Acid. It carries the genetic information of all living organisms."},
            {"q": "What is the function of the kidney?", "a": ["filter blood", "remove waste"], "explanation": "The kidneys filter blood and remove waste products from the body in the form of urine."},
            {"q": "What is respiration?", "a": ["breathing", "energy release", "oxygen"], "explanation": "Respiration is the process of releasing energy from food using oxygen. It happens in every cell."},
            {"q": "What is osmosis?", "a": ["water movement", "semi permeable"], "explanation": "Osmosis is the movement of water from a region of low concentration to high concentration through a semi-permeable membrane."},
            {"q": "What is the function of the liver?", "a": ["detoxification", "bile", "filter"], "explanation": "The liver filters blood, produces bile for digestion, and detoxifies harmful substances."},
            {"q": "What are the male reproductive cells called?", "a": ["sperm", "sperms"], "explanation": "The male reproductive cells are called sperms. They are produced in the testes."},
        ],
        "hard": [
            {"q": "What is the full form of RNA?", "a": ["ribonucleic acid"], "explanation": "RNA stands for Ribonucleic Acid. It helps in protein synthesis by carrying genetic information from DNA."},
            {"q": "What is mitosis?", "a": ["cell division", "two cells"], "explanation": "Mitosis is a type of cell division where one cell divides into two identical daughter cells."},
            {"q": "What is meiosis?", "a": ["four cells", "reproductive"], "explanation": "Meiosis is cell division that produces four daughter cells each with half the chromosomes, used for reproduction."},
            {"q": "What is the function of ribosomes?", "a": ["protein synthesis", "protein"], "explanation": "Ribosomes are responsible for protein synthesis. They translate messenger RNA into protein chains."},
            {"q": "What is homeostasis?", "a": ["maintaining balance", "internal balance"], "explanation": "Homeostasis is the ability of organisms to maintain a stable internal environment despite external changes."},
            {"q": "What is natural selection?", "a": ["survival of fittest", "darwin"], "explanation": "Natural selection is the process by which organisms better adapted to their environment tend to survive and reproduce. This is Darwin's theory."},
            {"q": "What is the function of white blood cells?", "a": ["immunity", "fight infection", "defence"], "explanation": "White blood cells protect the body against infection and disease. They are the immune cells."},
            {"q": "What is transpiration in plants?", "a": ["water loss", "evaporation"], "explanation": "Transpiration is the process by which plants lose water vapour through tiny pores called stomata on leaves."},
        ],
    },

    "english": {
        "simple": [
            {"q": "What is a noun?", "a": ["name", "person place thing"], "explanation": "A noun is a word that names a person, place, thing or idea. For example — book, city, happiness."},
            {"q": "What is a verb?", "a": ["action", "doing word"], "explanation": "A verb is a doing word or action word. For example — run, eat, sleep, write."},
            {"q": "What is an adjective?", "a": ["describing word", "describes noun"], "explanation": "An adjective is a word that describes a noun. For example — beautiful, tall, red, happy."},
            {"q": "What is a pronoun?", "a": ["replaces noun", "he she it"], "explanation": "A pronoun is a word used instead of a noun. For example — he, she, it, they, we."},
            {"q": "What is a sentence?", "a": ["group of words", "complete thought"], "explanation": "A sentence is a group of words that expresses a complete thought. It starts with a capital letter and ends with a full stop."},
            {"q": "What is the plural of child?", "a": ["children"], "explanation": "The plural of child is children. This is an irregular plural that does not follow the normal rule of adding s."},
            {"q": "What is an antonym?", "a": ["opposite word"], "explanation": "An antonym is a word with the opposite meaning. For example — hot and cold, big and small."},
            {"q": "What is a synonym?", "a": ["same meaning", "similar word"], "explanation": "A synonym is a word with the same or similar meaning. For example — happy and joyful."},
        ],
        "moderate": [
            {"q": "What is an adverb?", "a": ["modifies verb", "describes verb", "how when where"], "explanation": "An adverb modifies a verb, adjective or another adverb. It tells how, when, where or to what extent."},
            {"q": "What is a conjunction?", "a": ["joining word", "connects", "and but or"], "explanation": "A conjunction is a word that joins words, phrases or clauses. For example — and, but, or, because, although."},
            {"q": "What is a preposition?", "a": ["position", "in on at", "relationship"], "explanation": "A preposition shows the relationship between a noun and other words. For example — in, on, at, under, over."},
            {"q": "What is active voice?", "a": ["subject does action", "subject performs"], "explanation": "In active voice the subject performs the action. For example — The dog bit the man. This is the preferred form of writing."},
            {"q": "What is passive voice?", "a": ["subject receives action", "action done to subject"], "explanation": "In passive voice the subject receives the action. For example — The man was bitten by the dog."},
            {"q": "What is a simile?", "a": ["comparison using like or as"], "explanation": "A simile compares two things using the words like or as. For example — She is as brave as a lion."},
            {"q": "What is a metaphor?", "a": ["direct comparison", "without like or as"], "explanation": "A metaphor directly compares two things without using like or as. For example — Life is a journey."},
            {"q": "What is alliteration?", "a": ["same starting sound", "repetition of sound"], "explanation": "Alliteration is the repetition of the same starting sound in nearby words. For example — Peter Piper picked a peck."},
        ],
        "hard": [
            {"q": "What is onomatopoeia?", "a": ["sound words", "words that imitate sound"], "explanation": "Onomatopoeia is when a word imitates the sound it describes. For example — buzz, hiss, splash, crackle."},
            {"q": "What is a clause?", "a": ["group of words with subject and verb"], "explanation": "A clause is a group of words containing a subject and a verb. A main clause makes complete sense, a subordinate clause does not."},
            {"q": "What is personification?", "a": ["giving human qualities to non human"], "explanation": "Personification is giving human qualities to non-human things. For example — The wind whispered through the trees."},
            {"q": "What is hyperbole?", "a": ["exaggeration"], "explanation": "Hyperbole is a figure of speech using extreme exaggeration for emphasis. For example — I have told you a million times."},
            {"q": "What is irony?", "a": ["opposite meaning", "saying opposite"], "explanation": "Irony is saying something but meaning the opposite. For example — saying what a beautiful day during a storm."},
            {"q": "What is a participle?", "a": ["verb form used as adjective", "ing or ed form"], "explanation": "A participle is a verb form used as an adjective. Present participle ends in ing and past participle often ends in ed."},
            {"q": "What is reported speech?", "a": ["indirect speech", "reporting what someone said"], "explanation": "Reported speech or indirect speech is used to report what someone said without using their exact words."},
            {"q": "What is an oxymoron?", "a": ["contradictory words together"], "explanation": "An oxymoron combines contradictory words. For example — deafening silence, living dead, bittersweet."},
        ],
    },

    "history": {
        "simple": [
            {"q": "When did India get independence?", "a": ["1947", "august 15"], "explanation": "India got independence on August 15, 1947 from British rule."},
            {"q": "Who is the Father of the Nation?", "a": ["gandhi", "mahatma gandhi"], "explanation": "Mahatma Gandhi is the Father of the Nation. He led India through non-violence."},
            {"q": "When is India's Republic Day?", "a": ["january 26", "26 january"], "explanation": "India's Republic Day is on January 26. The Constitution came into effect on this day in 1950."},
            {"q": "Who built the Taj Mahal?", "a": ["shah jahan"], "explanation": "The Taj Mahal was built by Mughal Emperor Shah Jahan in memory of his wife Mumtaz Mahal."},
            {"q": "Who was the first Prime Minister of India?", "a": ["nehru", "jawaharlal nehru"], "explanation": "Jawaharlal Nehru was the first Prime Minister of India. He served from 1947 to 1964."},
            {"q": "Who was the first President of India?", "a": ["rajendra prasad"], "explanation": "Dr. Rajendra Prasad was the first President of India. He served from 1950 to 1962."},
            {"q": "When did World War 2 end?", "a": ["1945"], "explanation": "World War 2 ended in 1945. It was the deadliest conflict in human history."},
            {"q": "Who wrote the national anthem of India?", "a": ["tagore", "rabindranath tagore"], "explanation": "Rabindranath Tagore wrote Jana Gana Mana. He was a Nobel Prize winning poet."},
        ],
        "moderate": [
            {"q": "When was the Indian Constitution adopted?", "a": ["1949", "november 26 1949"], "explanation": "The Indian Constitution was adopted on November 26, 1949 and came into effect on January 26, 1950."},
            {"q": "Who was the last Viceroy of India?", "a": ["mountbatten", "lord mountbatten"], "explanation": "Lord Mountbatten was the last Viceroy of India. He oversaw the transfer of power in 1947."},
            {"q": "When did the French Revolution begin?", "a": ["1789"], "explanation": "The French Revolution began in 1789. It overthrew the monarchy and established a republic in France."},
            {"q": "What was the Salt March?", "a": ["dandi march", "gandhi march", "salt satyagraha"], "explanation": "The Salt March or Dandi March was led by Gandhi in 1930 to protest British salt tax by marching 240 miles to make salt from seawater."},
            {"q": "Who founded the Indian National Congress?", "a": ["allan octavian hume", "ao hume", "hume"], "explanation": "The Indian National Congress was founded by Allan Octavian Hume in 1885."},
            {"q": "What was the Quit India Movement?", "a": ["1942", "quit india"], "explanation": "The Quit India Movement was launched by Gandhi in 1942 demanding immediate independence from British rule."},
            {"q": "When did the first World War begin?", "a": ["1914"], "explanation": "World War 1 began in 1914 and ended in 1918. It was triggered by the assassination of Archduke Franz Ferdinand."},
            {"q": "Who was Subhas Chandra Bose?", "a": ["netaji", "freedom fighter", "indian national army"], "explanation": "Subhas Chandra Bose was a freedom fighter known as Netaji. He founded the Indian National Army to fight British rule."},
        ],
        "hard": [
            {"q": "What was the Rowlatt Act?", "a": ["1919", "sedition act", "arrest without trial"], "explanation": "The Rowlatt Act of 1919 allowed the British to arrest Indians without trial. Gandhi launched a protest against it."},
            {"q": "What was the Jallianwala Bagh massacre?", "a": ["1919", "amritsar massacre", "general dyer"], "explanation": "The Jallianwala Bagh massacre happened in 1919 when British General Dyer ordered troops to fire on unarmed Indians in Amritsar."},
            {"q": "What was the Non-Cooperation Movement?", "a": ["1920", "gandhi", "boycott"], "explanation": "The Non-Cooperation Movement was launched by Gandhi in 1920. Indians boycotted British goods, courts and institutions."},
            {"q": "What was the Treaty of Versailles?", "a": ["1919", "end of world war 1", "germany"], "explanation": "The Treaty of Versailles in 1919 formally ended World War 1. It imposed heavy penalties on Germany."},
            {"q": "What was the partition of India?", "a": ["1947", "india pakistan", "partition"], "explanation": "The partition of India in 1947 divided British India into two independent nations — India and Pakistan."},
            {"q": "Who was Tipu Sultan?", "a": ["tiger of mysore", "mysore ruler"], "explanation": "Tipu Sultan was the ruler of Mysore known as the Tiger of Mysore. He fought bravely against British forces."},
            {"q": "What was the Swadeshi Movement?", "a": ["1905", "use indian goods", "boycott british"], "explanation": "The Swadeshi Movement started in 1905 to boycott British goods and promote Indian-made products."},
            {"q": "What is the significance of Chauri Chaura?", "a": ["1922", "non cooperation stopped", "violence"], "explanation": "In 1922 protesters at Chauri Chaura burned a police station killing 22 policemen. Gandhi suspended the Non-Cooperation Movement after this."},
        ],
    },

    "geography": {
        "simple": [
            {"q": "What is the capital of India?", "a": ["new delhi", "delhi"], "explanation": "New Delhi is the capital of India. It is located in the northern part of the country."},
            {"q": "What is the longest river in the world?", "a": ["nile"], "explanation": "The Nile is the longest river in the world. It flows through northeastern Africa."},
            {"q": "What is the highest mountain in the world?", "a": ["mount everest", "everest"], "explanation": "Mount Everest is the highest mountain at 8849 metres. It is in the Himalayas."},
            {"q": "What is the largest ocean?", "a": ["pacific", "pacific ocean"], "explanation": "The Pacific Ocean is the largest ocean covering more than 30 percent of Earth's surface."},
            {"q": "What is the largest continent?", "a": ["asia"], "explanation": "Asia is the largest continent covering about 30 percent of Earth's land area."},
            {"q": "What is the smallest country?", "a": ["vatican", "vatican city"], "explanation": "Vatican City is the smallest country in the world. It is located inside Rome, Italy."},
            {"q": "What is the largest desert?", "a": ["sahara", "sahara desert"], "explanation": "The Sahara Desert is the largest hot desert located in North Africa."},
            {"q": "What is the longest river in India?", "a": ["ganga", "ganges"], "explanation": "The Ganga is the longest river in India. It is also considered sacred."},
        ],
        "moderate": [
            {"q": "What are the three layers of the Earth?", "a": ["crust mantle core", "crust", "mantle", "core"], "explanation": "The three layers of the Earth are crust, mantle and core. The crust is the outer layer we live on."},
            {"q": "What causes earthquakes?", "a": ["tectonic plates", "plate movement"], "explanation": "Earthquakes are caused by the movement of tectonic plates. When plates collide or slide, vibrations travel through the earth."},
            {"q": "What is the capital of Australia?", "a": ["canberra"], "explanation": "Canberra is the capital of Australia. Many people mistakenly think it is Sydney."},
            {"q": "What is a peninsula?", "a": ["land surrounded by water on three sides"], "explanation": "A peninsula is a piece of land surrounded by water on three sides. India itself is a peninsula."},
            {"q": "What is latitude?", "a": ["horizontal lines", "distance from equator"], "explanation": "Latitude is the distance north or south of the equator measured in degrees. The equator is 0 degrees latitude."},
            {"q": "What is the Tropic of Cancer?", "a": ["23.5 north", "latitude north"], "explanation": "The Tropic of Cancer is at 23.5 degrees north latitude. It passes through India, China and Mexico."},
            {"q": "What is a delta?", "a": ["river mouth", "sediment deposit"], "explanation": "A delta is a triangular deposit of sediment formed where a river meets the sea or a lake."},
            {"q": "What is a monsoon?", "a": ["seasonal wind", "seasonal rain"], "explanation": "A monsoon is a seasonal wind that brings heavy rainfall. India receives most of its rain from the southwest monsoon."},
        ],
        "hard": [
            {"q": "What is the International Date Line?", "a": ["180 degree", "longitude", "date changes"], "explanation": "The International Date Line is at 180 degrees longitude. Crossing it eastward subtracts a day and westward adds a day."},
            {"q": "What causes the seasons?", "a": ["earth tilt", "axial tilt", "23.5 degrees"], "explanation": "Seasons are caused by the 23.5 degree axial tilt of the Earth as it orbits the Sun."},
            {"q": "What is the Ring of Fire?", "a": ["volcanic zone", "pacific ocean", "earthquakes volcanoes"], "explanation": "The Ring of Fire is a zone around the Pacific Ocean with frequent earthquakes and volcanic eruptions."},
            {"q": "What is the difference between weather and climate?", "a": ["weather short term climate long term"], "explanation": "Weather is the short-term atmospheric conditions at a specific place. Climate is the average weather pattern of a region over a long period."},
            {"q": "What is the Greenwich Meridian?", "a": ["0 degree longitude", "prime meridian"], "explanation": "The Greenwich Meridian or Prime Meridian is at 0 degrees longitude. It passes through Greenwich, England."},
            {"q": "What is the Continental Shelf?", "a": ["shallow underwater land", "submerged land"], "explanation": "The Continental Shelf is the submerged extension of a continent under shallow sea water before the ocean floor drops steeply."},
            {"q": "What is El Nino?", "a": ["warm ocean current", "pacific warming"], "explanation": "El Nino is the warming of Pacific Ocean surface temperatures that disrupts normal weather patterns globally."},
            {"q": "What is the Coriolis effect?", "a": ["earth rotation effect", "deflection of winds"], "explanation": "The Coriolis effect is the deflection of moving objects caused by Earth's rotation. It makes winds curve to the right in the northern hemisphere."},
        ],
    },

    "science": {
        "simple": [
            {"q": "What is the chemical formula of water?", "a": ["h2o"], "explanation": "Water is made of two hydrogen and one oxygen atom. Its formula is H2O."},
            {"q": "How many planets are in our solar system?", "a": ["eight", "8"], "explanation": "There are 8 planets — Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune."},
            {"q": "What is the powerhouse of the cell?", "a": ["mitochondria"], "explanation": "Mitochondria produces energy for the cell in the form of ATP."},
            {"q": "What is the unit of force?", "a": ["newton"], "explanation": "The unit of force is Newton named after Sir Isaac Newton."},
            {"q": "What is the boiling point of water?", "a": ["100", "hundred"], "explanation": "Water boils at 100 degrees Celsius at standard pressure."},
            {"q": "What is the basic unit of life?", "a": ["cell"], "explanation": "The cell is the basic unit of life. All living things are made of cells."},
            {"q": "What is gravity?", "a": ["force", "pulls objects"], "explanation": "Gravity is the force that pulls objects towards the Earth. It keeps us on the ground."},
            {"q": "What gas do plants release during photosynthesis?", "a": ["oxygen"], "explanation": "Plants release oxygen during photosynthesis. This is the oxygen we breathe."},
        ],
        "moderate": [
            {"q": "What is Newton's first law?", "a": ["inertia", "law of inertia"], "explanation": "Newton's first law is the law of inertia. An object at rest stays at rest unless an external force acts on it."},
            {"q": "What is the full form of DNA?", "a": ["deoxyribonucleic acid"], "explanation": "DNA stands for Deoxyribonucleic Acid. It carries the genetic information of all living organisms."},
            {"q": "What is the SI unit of temperature?", "a": ["kelvin"], "explanation": "The SI unit of temperature is Kelvin. Zero Kelvin is the coldest possible temperature."},
            {"q": "What is osmosis?", "a": ["water movement", "semi permeable"], "explanation": "Osmosis is the movement of water from low concentration to high concentration through a semi-permeable membrane."},
            {"q": "What is the pH of an acid?", "a": ["less than 7", "below 7"], "explanation": "An acid has pH less than 7. The lower the pH the stronger the acid."},
            {"q": "What is the formula of glucose?", "a": ["c6h12o6"], "explanation": "The chemical formula of glucose is C6H12O6. It is the primary source of energy for cells."},
            {"q": "What is refraction?", "a": ["bending of light", "light bends"], "explanation": "Refraction is the bending of light as it passes from one medium to another of different density."},
            {"q": "What is the function of kidneys?", "a": ["filter blood", "remove waste"], "explanation": "Kidneys filter blood and remove waste products from the body as urine."},
        ],
        "hard": [
            {"q": "What is the speed of light?", "a": ["3 lakh", "300000", "three lakh"], "explanation": "The speed of light is 3 lakh kilometres per second. Nothing travels faster than light."},
            {"q": "What is Avogadro's number?", "a": ["6.022", "avogadro"], "explanation": "Avogadro's number is 6.022 times 10 to the power 23. It is the number of particles in one mole of a substance."},
            {"q": "What is nuclear fission?", "a": ["splitting atom", "atom splits"], "explanation": "Nuclear fission is splitting a heavy nucleus into smaller nuclei releasing large amounts of energy. It is used in nuclear reactors."},
            {"q": "What is the formula for kinetic energy?", "a": ["half mv squared", "half mass velocity squared"], "explanation": "Kinetic energy equals half times mass times velocity squared. KE = half mv squared."},
            {"q": "What is natural selection?", "a": ["survival of fittest", "darwin"], "explanation": "Natural selection is Darwin's theory that organisms better adapted to their environment survive and reproduce more."},
            {"q": "What is the Doppler effect?", "a": ["frequency change", "sound change"], "explanation": "The Doppler effect is the change in frequency of a wave as its source moves relative to the observer."},
            {"q": "What is homeostasis?", "a": ["maintaining balance", "internal balance"], "explanation": "Homeostasis is the ability of organisms to maintain a stable internal environment despite external changes."},
            {"q": "What is electromagnetic induction?", "a": ["faraday", "magnetic field produces current"], "explanation": "Electromagnetic induction is the production of electric current by a changing magnetic field. Discovered by Michael Faraday."},
        ],
    },

    "math": {
        "simple": [
            {"q": "What is the value of pi?", "a": ["3.14", "three point one four"], "explanation": "Pi is approximately 3.14159. It is the ratio of the circumference of a circle to its diameter."},
            {"q": "What is the square root of 16?", "a": ["4", "four"], "explanation": "The square root of 16 is 4. Because 4 times 4 equals 16."},
            {"q": "What is the square root of 25?", "a": ["5", "five"], "explanation": "The square root of 25 is 5. Because 5 times 5 equals 25."},
            {"q": "What is 15 percent of 100?", "a": ["15", "fifteen"], "explanation": "15 percent of 100 is 15. Percent means per hundred so 15 percent of 100 is simply 15."},
            {"q": "How many sides does a triangle have?", "a": ["three", "3"], "explanation": "A triangle has 3 sides. The sum of all angles in a triangle is 180 degrees."},
            {"q": "How many sides does a hexagon have?", "a": ["six", "6"], "explanation": "A hexagon has 6 sides. Honeycombs are made of hexagonal cells."},
            {"q": "What is the area of a square with side 4?", "a": ["16", "sixteen"], "explanation": "Area of a square equals side times side. So 4 times 4 equals 16 square units."},
            {"q": "What is 2 to the power 3?", "a": ["8", "eight"], "explanation": "2 to the power 3 means 2 times 2 times 2 which equals 8."},
        ],
        "moderate": [
            {"q": "What is the Pythagoras theorem?", "a": ["a squared plus b squared equals c squared", "hypotenuse"], "explanation": "Pythagoras theorem states that in a right triangle, the square of the hypotenuse equals the sum of squares of the other two sides."},
            {"q": "What is the sum of angles in a triangle?", "a": ["180", "one hundred eighty"], "explanation": "The sum of all three angles in any triangle is always 180 degrees."},
            {"q": "What is the area formula of a circle?", "a": ["pi r squared", "pi times radius squared"], "explanation": "The area of a circle is pi times radius squared. If radius is r, area equals pi r squared."},
            {"q": "What is a prime number?", "a": ["divisible only by 1 and itself"], "explanation": "A prime number is divisible only by 1 and itself. Examples are 2, 3, 5, 7, 11, 13."},
            {"q": "What is the HCF of 12 and 18?", "a": ["6", "six"], "explanation": "The Highest Common Factor of 12 and 18 is 6. The factors of 12 are 1,2,3,4,6,12 and 18 are 1,2,3,6,9,18."},
            {"q": "What is simple interest formula?", "a": ["principal rate time", "prt divided by 100"], "explanation": "Simple Interest equals Principal times Rate times Time divided by 100. SI equals PRT divided by 100."},
            {"q": "What is a quadratic equation?", "a": ["degree 2", "ax squared plus bx plus c"], "explanation": "A quadratic equation has degree 2. Its standard form is ax squared plus bx plus c equals 0."},
            {"q": "What is the perimeter of a circle called?", "a": ["circumference"], "explanation": "The perimeter of a circle is called circumference. It equals 2 times pi times radius."},
        ],
        "hard": [
            {"q": "What is the quadratic formula?", "a": ["negative b plus minus", "discriminant"], "explanation": "The quadratic formula is x equals negative b plus or minus square root of b squared minus 4ac all divided by 2a."},
            {"q": "What is a logarithm?", "a": ["inverse of exponent", "power"], "explanation": "A logarithm is the inverse of exponentiation. Log base b of x equals y means b to the power y equals x."},
            {"q": "What is a matrix?", "a": ["rectangular array", "rows and columns"], "explanation": "A matrix is a rectangular array of numbers arranged in rows and columns. It is used in linear algebra."},
            {"q": "What is differentiation?", "a": ["rate of change", "derivative"], "explanation": "Differentiation finds the rate of change of a function. The derivative of a function tells us how fast it changes."},
            {"q": "What is integration?", "a": ["area under curve", "reverse of differentiation"], "explanation": "Integration is the reverse of differentiation. It finds the area under a curve and is used to solve accumulation problems."},
            {"q": "What is the binomial theorem?", "a": ["expansion of a plus b to power n"], "explanation": "The binomial theorem gives the expansion of a plus b raised to power n as a sum of terms involving binomial coefficients."},
            {"q": "What is a vector?", "a": ["magnitude and direction"], "explanation": "A vector is a quantity that has both magnitude and direction. Velocity, force and acceleration are vectors."},
            {"q": "What is probability?", "a": ["likelihood of event", "between 0 and 1"], "explanation": "Probability measures the likelihood of an event. It ranges from 0 (impossible) to 1 (certain)."},
        ],
    },

    "computer": {
        "simple": [
            {"q": "What does CPU stand for?", "a": ["central processing unit"], "explanation": "CPU stands for Central Processing Unit. It is the brain of the computer that processes all instructions."},
            {"q": "What does RAM stand for?", "a": ["random access memory"], "explanation": "RAM stands for Random Access Memory. It is the temporary memory that stores data currently being used."},
            {"q": "What is a computer virus?", "a": ["malicious program", "harmful software"], "explanation": "A computer virus is a malicious program that replicates itself and damages files or slows down the computer."},
            {"q": "What does HTML stand for?", "a": ["hypertext markup language"], "explanation": "HTML stands for HyperText Markup Language. It is used to create web pages."},
            {"q": "What is the full form of WWW?", "a": ["world wide web"], "explanation": "WWW stands for World Wide Web. It is a system of internet servers that support documents formatted in HTML."},
            {"q": "What is a keyboard shortcut to copy?", "a": ["ctrl c", "control c"], "explanation": "The keyboard shortcut to copy is Ctrl C. To paste use Ctrl V and to cut use Ctrl X."},
            {"q": "What does USB stand for?", "a": ["universal serial bus"], "explanation": "USB stands for Universal Serial Bus. It is used to connect devices like pen drives, keyboards and mice to computers."},
            {"q": "What is an operating system?", "a": ["system software", "manages hardware"], "explanation": "An operating system is system software that manages computer hardware and software. Examples are Windows, Mac OS and Linux."},
        ],
        "moderate": [
            {"q": "What is the full form of URL?", "a": ["uniform resource locator"], "explanation": "URL stands for Uniform Resource Locator. It is the address of a web page on the internet."},
            {"q": "What is binary code?", "a": ["0 and 1", "base 2", "zeros and ones"], "explanation": "Binary code uses only 0 and 1 to represent data. All computer data is ultimately stored and processed as binary."},
            {"q": "What is a database?", "a": ["organised collection of data"], "explanation": "A database is an organised collection of structured data stored electronically. Examples are MySQL and Oracle."},
            {"q": "What does IP stand for in IP address?", "a": ["internet protocol"], "explanation": "IP stands for Internet Protocol. An IP address is a unique number assigned to each device on a network."},
            {"q": "What is the full form of PDF?", "a": ["portable document format"], "explanation": "PDF stands for Portable Document Format. It is a file format that preserves document formatting across platforms."},
            {"q": "What is a compiler?", "a": ["translates code", "converts source code"], "explanation": "A compiler translates high-level programming language code into machine language that the computer can execute."},
            {"q": "What is the full form of ROM?", "a": ["read only memory"], "explanation": "ROM stands for Read Only Memory. It stores permanent data that cannot be changed and is not lost when power is off."},
            {"q": "What is a LAN?", "a": ["local area network"], "explanation": "LAN stands for Local Area Network. It connects computers within a small area like a school or office."},
        ],
        "hard": [
            {"q": "What is an algorithm?", "a": ["step by step instructions", "set of rules"], "explanation": "An algorithm is a step-by-step set of instructions to solve a problem. All programs are based on algorithms."},
            {"q": "What is object oriented programming?", "a": ["oop", "objects classes"], "explanation": "Object oriented programming uses objects and classes to organise code. It supports concepts like inheritance, encapsulation and polymorphism."},
            {"q": "What is recursion?", "a": ["function calls itself"], "explanation": "Recursion is when a function calls itself to solve a problem. It breaks a problem into smaller similar subproblems."},
            {"q": "What is a boolean?", "a": ["true or false", "binary value"], "explanation": "A boolean is a data type with only two values — true or false. It is fundamental to all programming logic."},
            {"q": "What is machine learning?", "a": ["ai learns from data", "computers learn"], "explanation": "Machine learning is a branch of AI where computers learn from data to make predictions without being explicitly programmed."},
            {"q": "What is cloud computing?", "a": ["internet based computing", "remote servers"], "explanation": "Cloud computing delivers computing services like storage and processing over the internet. Examples are Google Drive and AWS."},
            {"q": "What is encryption?", "a": ["encoding data", "secure data"], "explanation": "Encryption is the process of encoding data so only authorised parties can read it. It is fundamental to internet security."},
            {"q": "What is the difference between RAM and ROM?", "a": ["ram temporary rom permanent"], "explanation": "RAM is temporary memory that loses data when power is off. ROM is permanent memory that retains data even when power is off."},
        ],
    },

}

# ── Topic matcher ──────────────────────────────────────────
def match_topic(topic):
    topic = topic.lower().strip()
    if "physics" in topic:
        return "physics"
    elif "chemistry" in topic or "chem" in topic:
        return "chemistry"
    elif "biology" in topic or "bio" in topic:
        return "biology"
    elif "english" in topic or "grammar" in topic or "language" in topic:
        return "english"
    elif "history" in topic:
        return "history"
    elif "geography" in topic or "geo" in topic:
        return "geography"
    elif "science" in topic:
        return "science"
    elif "math" in topic or "maths" in topic or "mathematics" in topic:
        return "math"
    elif "computer" in topic or "computers" in topic or "it" in topic:
        return "computer"
    else:
        return None

# ── Quiz Engine ────────────────────────────────────────────
class QuizEngine:
    def __init__(self):
        self.score = 0
        self.total = 0
        self.is_running = False
        self.stop_requested = False

    def check_answer(self, student_answer, correct_answers):
        student_lower = student_answer.lower().strip()
        for ans in correct_answers:
            if ans.lower() in student_lower:
                return True
        return False

    def ask_one_question(self, q, speak_fn, listen_fn):
        self.total += 1
        attempts = 0
        max_attempts = 2

        speak_fn(f"Question {self.total}. {q['q']}")
        time.sleep(3)

        while attempts < max_attempts:
            if self.stop_requested:
                return "stop"

            answer = listen_fn()

            if answer and any(word in answer for word in ["stop", "exit", "quit", "stop quiz", "end", "finish"]):
                self.stop_requested = True
                return "stop"

            if not answer:
                speak_fn("I did not hear you. Please try again.")
                time.sleep(2)
                attempts += 1
                if attempts >= max_attempts:
                    speak_fn(f"The correct answer is {q['a'][0]}.")
                    time.sleep(0.5)
                    speak_fn(q['explanation'])
                    return "wrong"
                continue

            if self.check_answer(answer, q["a"]):
                self.score += 1
                praises = [
                    "Excellent! That is correct!",
                    "Well done! You got it right!",
                    "Outstanding! Correct answer!",
                    "Brilliant! That is right!",
                    "Perfect! Great job!"
                ]
                speak_fn(random.choice(praises))
                time.sleep(0.5)
                speak_fn(q['explanation'])
                time.sleep(1)
                return "correct"
            else:
                attempts += 1
                if attempts < max_attempts:
                    speak_fn("That is not correct. Please try once more.")
                    time.sleep(3)
                else:
                    speak_fn(f"The correct answer is {q['a'][0]}.")
                    time.sleep(0.5)
                    speak_fn(q['explanation'])
                    time.sleep(1)
                    return "wrong"

        return "wrong"

    def start(self, speak_fn, listen_fn):
        self.score = 0
        self.total = 0
        self.is_running = True
        self.stop_requested = False

        speak_fn("Welcome to Quiz Mode!")
        time.sleep(0.5)

        # Step 1 — Ask subject
        speak_fn("Which subject do you want? You can say physics, chemistry, biology, english, history, geography, science, math, or computer.")
        time.sleep(2)
        topic = listen_fn()

        if not topic:
            topic = "science"

        if any(word in topic for word in ["stop", "exit", "quit"]):
            speak_fn("Quiz cancelled.")
            self.is_running = False
            return

        matched_topic = match_topic(topic)
        display_topic = matched_topic if matched_topic else "general knowledge"
        speak_fn(f"Great! You chose {display_topic}.")
        time.sleep(2)

        # Step 2 — Ask difficulty
        speak_fn("Now say simple, moderate, or hard.")
        time.sleep(2)
        difficulty_input = listen_fn()

        if not difficulty_input:
            difficulty = "simple"
        elif "hard" in difficulty_input or "difficult" in difficulty_input or "advanced" in difficulty_input:
            difficulty = "hard"
        elif "moderate" in difficulty_input or "medium" in difficulty_input:
            difficulty = "moderate"
        else:
            difficulty = "simple"

        speak_fn(f"Starting {difficulty} level quiz on {display_topic}. Say stop anytime to end.")
        time.sleep(1)
        speak_fn("Let us begin!")
        time.sleep(2)

        # Step 3 — Get questions based on subject AND difficulty
        if matched_topic and matched_topic in QUIZ_BANK:
            subject_bank = QUIZ_BANK[matched_topic]
            if isinstance(subject_bank, dict):
                # Subject has difficulty levels
                questions = subject_bank.get(difficulty, subject_bank.get("simple", [])).copy()
            else:
                questions = subject_bank.copy()
        else:
            # General knowledge — use old simple/moderate/hard banks
            gk_bank = {
                "simple": [
                    {"q": "What is the capital of India?", "a": ["new delhi", "delhi"], "explanation": "New Delhi is the capital of India."},
                    {"q": "What is the national bird of India?", "a": ["peacock"], "explanation": "The Peacock is the national bird of India."},
                    {"q": "How many planets are in our solar system?", "a": ["eight", "8"], "explanation": "There are 8 planets in our solar system."},
                    {"q": "Who is the Father of the Nation?", "a": ["gandhi", "mahatma gandhi"], "explanation": "Mahatma Gandhi is the Father of the Nation of India."},
                    {"q": "What is the national animal of India?", "a": ["tiger", "bengal tiger"], "explanation": "The Bengal Tiger is the national animal of India."},
                ],
                "moderate": [
                    {"q": "What is the longest river in India?", "a": ["ganga", "ganges"], "explanation": "The Ganga is the longest river in India."},
                    {"q": "When did India get independence?", "a": ["1947", "august 15"], "explanation": "India got independence on August 15, 1947."},
                    {"q": "Who wrote the national anthem?", "a": ["tagore", "rabindranath tagore"], "explanation": "Rabindranath Tagore wrote Jana Gana Mana."},
                    {"q": "What is the highest mountain?", "a": ["mount everest", "everest"], "explanation": "Mount Everest is the highest mountain at 8849 metres."},
                    {"q": "What is the largest ocean?", "a": ["pacific", "pacific ocean"], "explanation": "The Pacific Ocean is the largest ocean."},
                ],
                "hard": [
                    {"q": "What is the speed of light?", "a": ["3 lakh", "300000", "three lakh"], "explanation": "The speed of light is 3 lakh kilometres per second."},
                    {"q": "What is the value of pi?", "a": ["3.14", "three point one four"], "explanation": "Pi is approximately 3.14159."},
                    {"q": "Who was the first President of India?", "a": ["rajendra prasad"], "explanation": "Dr. Rajendra Prasad was the first President of India."},
                    {"q": "What is the smallest country?", "a": ["vatican", "vatican city"], "explanation": "Vatican City is the smallest country in the world."},
                    {"q": "What is the largest desert?", "a": ["sahara", "sahara desert"], "explanation": "The Sahara Desert is the largest hot desert."},
                ],
            }
            questions = gk_bank.get(difficulty, gk_bank["simple"]).copy()

        if not questions:
            speak_fn("Sorry I could not find questions for this topic. Starting general knowledge instead.")
            questions = [
                {"q": "What is the capital of India?", "a": ["new delhi"], "explanation": "New Delhi is the capital of India."},
                {"q": "What is the national bird of India?", "a": ["peacock"], "explanation": "Peacock is the national bird of India."},
            ]

        random.shuffle(questions)

        # Ask questions
        for q in questions:
            if not self.is_running or self.stop_requested:
                break
            result = self.ask_one_question(q, speak_fn, listen_fn)
            if result == "stop":
                speak_fn("Quiz stopped.")
                break
            time.sleep(1)

        self.is_running = False
        self.show_final_score(speak_fn)

    def show_final_score(self, speak_fn):
        if self.total == 0:
            speak_fn("No questions were answered. Goodbye!")
            return

        percentage = int((self.score / self.total) * 100)
        speak_fn("Quiz complete!")
        time.sleep(0.3)
        speak_fn(f"You answered {self.total} questions.")
        time.sleep(0.3)
        speak_fn(f"Your score is {self.score} out of {self.total}. That is {percentage} percent.")
        time.sleep(0.3)

        if percentage >= 80:
            speak_fn("Outstanding! You are doing amazingly well. Keep it up!")
        elif percentage >= 60:
            speak_fn("Good job! A little more practice and you will be excellent!")
        elif percentage >= 40:
            speak_fn("Not bad! Keep studying and you will do better next time!")
        else:
            speak_fn("Keep practicing! Every expert was once a beginner. Do not give up!")

# ── Global quiz instance ───────────────────────────────────
quiz = QuizEngine()

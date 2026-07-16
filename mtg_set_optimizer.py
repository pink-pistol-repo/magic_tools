import requests
import time

deck = [
 "Ace, Fearless Rebel",
 "Adaptive Omnitool",
 "Akki Battle Squad",
 "Argentum Armor",
 "Avalanche of Sector 7",
 "Barret Wallace",
 "Barret, Avalanche Leader",
 "Basilisk Collar",
 "Belt of Giant Strength",
 "Blackblade Reforged",
 "Blacksmith's Talent",
 "Bladegraft Aspirant",
 "Bone Sabres",
 "Chainsaw",
 "Champion's Helm",
 "Chishiro, the Shattered Blade",
 "Colossus Hammer",
 "Conformer Shuriken",
 "Conqueror's Flail",
 "Deserter's Disciple",
 "Diamond Pick-Axe",
 "Dragonspark Reactor",
 "Dragonwing Glider",
 "Firion, Wild Rose Warrior",
 "Goldwardens' Gambit",
 "Grappling Hook",
 "Hot Soup",
 "Invigorating Hot Spring",
 "Judgment Bolt",
 "Kessig Wolf Run",
 "Lightning Greaves",
 "Lotus Ring",
 "Mage Slayer",
 "Mirror-Style Master",
 "Mosswort Bridge",
 "One with the Kami",
 "Oxidda Finisher",
 "Raubahn, Bull of Ala Mhigo",
 "Rebel Salvo",
 "Reckless Crew",
 "Reckless Fireweaver",
 "Red XIII, Proud Warrior",
 "Rootbound Crag",
 "Saddle of the Cavalier",
 "Sarinth Steelseeker",
 "Signature Slam",
 "Silkguard",
 "Skullclamp",
 "Smellerbee, Rebel Fighter",
 "Sparring Collar",
 "Spinerock Knoll",
 "Staff of Titania",
 "Stoneforge Masterwork",
 "Summoning Materia",
 "Swiftfoot Boots",
 "Terramorphic Expanse",
 "Thundering Raiju",
 "Towashi Guide-Bot",
 "Upriser Renegade",
 "Yuffie, Materia Hunter"
    ]

def find_card_prints(card_name):
    url = f"https://api.scryfall.com/cards/search?q={card_name}&unique=prints"
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout = 5)
    if response.status_code == 200:
        # Parse the response as JSON data
        data = response.json()
        #print("Success! Response JSON:")
        #print(data["data"])
        return data
    else:
        print(f"Failed with status code: {response.status_code}")

def set_frequency(deck):
    set_freqs = {}
    for i in range(0, len(deck)):
        time.sleep(20)
        data = find_card_prints(deck[i])
        for card in data["data"]:
            if card["set"] in set_freqs.keys():
                set_freqs[card["set"]] += 1
            else:
                set_freqs[card["set"]] = 1
    del set_freqs["sld"]
    return dict(sorted(set_freqs.items(), key=lambda x:x[1], reverse=True))

deck_freqs = set_frequency(deck)

def sort_by_pack(deck, set_freqs):
    bins = {}
    for card in deck:
        placed = False
        data = find_card_prints(card)
        print(f"Checking {card}, it has {data["total_cards"]} prints")
        for set, freq in set_freqs.items():
            for prints in data["data"]:
                if set == prints["set"] and set in bins.keys():
                    bins[set].append(card)
                    placed = True
                    break
                elif set == prints["set"] and set not in bins.keys():
                    bins[set] = [card]
                    placed = True
                    break
            if placed == True:
                break
    return bins

solution = sort_by_pack(deck, deck_freqs)
print(solution)

# find how many times a set appears in the decklist, turn this into a dictionary
# Then place cards in bins based on the set they appear in that pops up the most in the deck

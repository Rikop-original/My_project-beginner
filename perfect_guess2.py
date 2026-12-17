import random
animal_looks = {
    "Lion": {
        "fur_color": "Golden to tawny",
        "distinctive_features": "Large, prominent mane around the face",
        "body_shape": "Muscular and powerful",
        "skin_texture": "Thick and coarse",
        "size_impression": "Large apex predator"
    },
    "Tiger": {
        "fur_color": "Orange to deep black stripes",
        "distinctive_features": "Bold, vertical black stripes on an orange base",
        "body_shape": "Long, sinuous, and powerful",
        "skin_texture": "Short, dense fur",
        "size_impression": "Massive feline predator"
    },
    "Elephant": {
        "skin_texture": "Thick, wrinkled, greyish-brown hide",
        "distinctive_features": "Long, prehensile trunk, large flapping ears",
        "body_shape": "Massive, barrel-shaped torso",
        "size_impression": "The largest land mammal"
    },
    "Dolphin": {
        "skin_texture": "Smooth and sleek",
        "distinctive_features": "Streamlined, torpedo-like body; dorsal fin on the back",
        "body_shape": "Hydrodynamic (designed for water speed)",
        "size_impression": "Medium to large marine mammal"
    },
    "Eagle": {
        "feathers": "Broad, pointed wings",
        "distinctive_features": "Sharp talons and piercing gaze",
        "body_shape": "Aerodynamic and streamlined for flight",
        "skin_texture": "Feathers providing insulation",
        "size_impression": "Large raptor bird"
    },
    "Penguin":
    {
        "feathers": "Dense, waterproof plumage",
        "distinctive_features": "Short, stout build adapted for cold water/ice",
        "body_shape": "Stout and compact",
        "skin_texture": "Dense feathers providing excellent insulation",
        "size_impression": "Compact aquatic bird"
    },
    "Snake": {
        "skin_texture": "Scaly, dry, and often glossy",
        "distinctive_features": "Long, serpentine body",
        "body_shape": "Elongated and flexible",
        "size_impression": "Varies greatly, often very long"
    },
    "Shark": {
        "skin_texture": "Smooth, tough, and wet",
        "distinctive_features": "Powerful, crescent-shaped body; prominent dorsal fin",
        "body_shape": "Fusiform (torpedo shape)",
        "size_impression": "Apex aquatic predator"
    },
    "Giraffe": {
        "skin_texture": "Smooth, relatively thin hide",
        "distinctive_features": "Extremely long neck and legs",
        "body_shape": "Tall and slender",
        "size_impression": "Very tall terrestrial mammal"
    },
    "Chimpanzee": {
        "fur_color": "Dark brown to black",
        "distinctive_features": "Arched back, long arms, distinctive facial features",
        "body_shape": "Flexible and agile",
        "skin_texture": "Smooth skin",
        "size_impression": "Medium primate"
    },
    "Butterfly": {
        "wings": "Vibrant orange and black patterns",
        "distinctive_features": "Large, patterned wings; delicate body",
        "body_shape": "Small and delicate",
        "skin_texture": "Soft, velvety texture on the wings",
        "size_impression": "Small insect"
    },
    "Polar Bear": {
        "fur_color": "Thick, brilliant white",
        "distinctive_features": "Dense undercoat for extreme cold; black nose",
        "body_shape": "Very robust and stocky",
        "skin_texture": "Extremely thick fur layer",
        "size_impression": "Very large, powerful carnivore"
    },
    "Crocodile":
    {
        "skin_texture": "Thick, rough, and scaly",
        "distinctive_features": "Heavy armor plating along the back; powerful jaw structure",
        "body_shape": "Broad and low to the ground",
        "size_impression": "Large ambush predator"
    },
    "Octopus": {
        "skin_texture": "Smooth, wet, and slick",
        "distinctive_features": "Eight limbs (tentacles), highly intelligent eyes",
        "body_shape": "Soft and amorphous (lack of rigid skeleton)",
        "size_impression": "Medium-sized cephalopod"
    },
    "Horse": {
        "coat_type": "Short, smooth hair (depending on breed)",
        "distinctive_features": "Long, slender legs; mane and tail structure",
        "body_shape": "Athletic and elongated",
        "skin_texture": "Smooth hide",
        "size_impression": "Large herbivore"
    },
    "Zebra": {
        "coat_color": "Alternating black and white stripes",
        "distinctive_features": "Distinctive striped pattern across the entire body",
        "body_shape": "Equine (horse-like) build",
        "skin_texture": "Smooth coat",
        "size_impression": "Medium herbivore"
    },
    "Sloth": {
        "fur_color": "Brown to grayish-brown",
        "distinctive_features": "Long, dangling limbs; slow, relaxed posture",
        "body_shape": "Flabby and elongated",
        "skin_texture": "Soft and somewhat wrinkled",
        "size_impression": "Slow-moving arboreal mammal"
    },
    "Vulture":
    {
        "feathers": "Matted, coarse, and often dark/grayish",
        "distinctive_features": "Large wingspan; prominent beak structure",
        "body_shape": "Large and sturdy",
        "skin_texture": "Rougher texture on the neck and head",
        "size_impression": "Large scavenger bird"
    },
    "Whale": {
        "skin_texture": "Thick, leathery skin",
        "distinctive_features": "Massive size; immense size of the fluke (tail)",
        "body_shape": "Long, streamlined body optimized for swimming",
        "size_impression": "Largest animal on Earth"
    },
    "Spider": {
        "c1": "Segmented body structure",
        "distinctive_features": "Complex silk-producing spinnerets; eight legs",
        "body_shape": "Small, intricate structure built around a web",
        "skin_texture": "Slightly chitinous or rough exoskeleton",
        "size_impression": "Very small invertebrate"
    }
}

secret = random.choice(list(animal_looks.keys()))
clue = animal_looks[secret]
print("Welcome to the game of guess the animal🤗🤗🤗\nThe Computer has already Selected a secret animal😍😍😍\nGuess the animal in 5 clues🥱🥱🥱\n\n")

cn = 1

for i, value in clue.items():
    print(f"\n[Clue {cn}] {i}: {value}")
    m=input("guess the animal : ").strip().lower()
    if(m == secret.lower()):
        print(f"\n Correct🎊🎊🎊! You guessed it right. The animal is {secret}")
        break
    else:
        print("\nproccesing next clue....\n")
        cn +=1

if(cn==1):
    print("You got ⭐⭐⭐⭐⭐")
elif(cn==2):
    print("You got ⭐⭐⭐⭐") 
elif(cn==3):  
    print("You got ⭐⭐⭐")
elif(cn==3):    
    print("You got ⭐⭐")
else:
    print("You got ⭐")
    
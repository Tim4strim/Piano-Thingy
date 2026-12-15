from pygame import mixer

def loadsounds(keys):
    sounds = {}
    for key,filename in keys.items():
        sounds[key] = mixer.Sound(f"assets/{filename}")
    return sounds
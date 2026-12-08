from time import sleep, time
from colorama import Fore, Back, Style, init
init(autoreset=True)

barcodes = []

colors = list("roygbv")

with open('day4.txt') as infile:
    barcodes = [line.strip() for line in infile.readlines()]

def check_pattern(pattern, string):
    chars_matched = 0
    for i in range(len(string)):
        if (string[i] != "?") and (string[i] != pattern[i%len(pattern)]):
            return chars_matched, False
        chars_matched += 1
    return chars_matched, True

def pattern_finder(string, clues = []):
    patterns = [""]
    #print(Fore.RED + string)
    #sleep(0.1)
    
    real_clues = []
    max_clue_size = 0
    if len(clues) > 0:
        max_clue_size = len(max(clues, key=len))
        for clue in clues:
            chars_matched, full_match = check_pattern(clue, string[0:max_clue_size])
            if full_match:
                real_clues.append(clue)

    #print(f"{Fore.GREEN} Clues: {real_clues}")

    for i in range(max_clue_size, len(string)):
        substring = string[:i+1]
        #print(Fore.CYAN + f"{patterns}")
        #print(Fore.MAGENTA + substring)
        if len(real_clues) > 0 and i == max_clue_size:
            new_patterns = real_clues
        else:
            new_patterns = []
        
        for p_index, pattern in enumerate(patterns):

            # Comprobar el patron sin añadir color
            if len(pattern) > 0:
                #print(Fore.MAGENTA + substring + Fore.WHITE + " - " + Fore.BLUE + str(pattern))
                chars_matched, full_match = check_pattern(pattern, substring)
                if full_match:
                    #print(Fore.GREEN + pattern)
                    new_patterns.append(pattern)
            
            # Comprobar patrón añadiendo colores
            for c in colors:
                new_pattern = pattern + c
                #print(Fore.MAGENTA + substring + Fore.WHITE + " - " + Fore.BLUE + str(new_pattern))
                chars_matched, full_match = check_pattern(new_pattern, substring)
                if full_match:
                    #print(Fore.GREEN + new_pattern)
                    new_patterns.append(new_pattern)
        
        #print(Fore.WHITE + f"{new_patterns}")

        # Limpio los subpatrones dentro de los patrones
        patterns = new_patterns

        #print(Fore.YELLOW + f"{patterns}")

        # Compruebo si los patterns encontrados son full match
        full_match_patterns = []
        for pattern in patterns:
            chars_matched, full_match = check_pattern(pattern, string)
            if full_match:
                full_match_patterns.append(pattern)

        if len(full_match_patterns) > 0:
            full_pattern_min_len = len(min(full_match_patterns, key=len))
            full_match_patterns = [p for p in full_match_patterns if len(p) == full_pattern_min_len]
            #print(Fore.GREEN + f"{full_match_patterns}")
            return full_match_patterns

    return [string]

start_time = time()

printer_instructions = [] 
for barcode in barcodes:
    printer_instructions.append(pattern_finder(barcode)[0])

#print(f"Printer instructions: {printer_instructions}")
print(f"Printer length: {len(''.join(printer_instructions))}")
print(f"Time: {(time()-start_time)//1}")


    
waypoints_pattern = 'roygbv'
waypoints_str = ''
program_str = ''

with open('day2.txt') as infile:
    program_str = infile.readlines()[0].strip()
    print(len(program_str))

def check_waypoints(wps, size=len(waypoints_pattern)*2):
    while(len(wps) < size):
        wps += waypoints_pattern
    return wps.replace(wps[0], '^', 1)  # Marco mi posicion actual 


def calculate_distance(program_str, waypoints_str):
    total_distance = 0
    program_step = 0
    while program_step < len(program_str):
        
        waypoints_str = check_waypoints(waypoints_str)   # Calculo la minima rotacion
        jump = waypoints_str.find(program_str[program_step])
        if jump != 6:
            print(f"program_str[{program_step}]: {program_str[program_step]}, waypoints_str: {waypoints_str}, jump: {jump}")
        
        total_distance += waypoints_str.find(program_str[program_step])  # Distancia hasta el siguiente waypoints
        waypoints_str = waypoints_str[jump:]    # Limpio los waypoints anteriores

        program_step+= 1
    
    return total_distance

total_distance = calculate_distance(program_str, waypoints_str)
print(f'Total distance: {total_distance}')


############## PART 2 ##############

sorter_weights = {'r': 6, 'o': 6, 'y': 6, 'g': 6, 'b': 6, 'v': 6}
sorter_weights[waypoints_pattern[0]] = 0
print(f"sorter_weights: {sorter_weights}")

def rearangedSize():
    count = 0
    for weight in sorter_weights:
        if sorter_weights[weight] <= 5:
            count += rearanged_program_str.count(weight)
    return count

def getNextProgramChr(next_waypoints):
    for chr in next_waypoints[::-1]:
        for weight in sorter_weights:
            if sorter_weights[weight] > 5 and chr == weight:
                return chr
    return None

for i in range(1,6):
    rearanged_program_str = ''.join(sorted(program_str, key=lambda x: sorter_weights[x]))
    print(f"rearanged_program_str: {rearanged_program_str}")

    rearanged_size = rearangedSize()
    print(f"rearanged_size: {rearanged_size}")

    next_waypoints = check_waypoints(waypoints_str, size=rearanged_size+1)[rearanged_size:]  # Limpio los waypoints anteriores
    print(f"next_waypoints: {next_waypoints}")

    next_program_chr = getNextProgramChr(next_waypoints)
    print(f"next_program_chr: {next_program_chr}")

    sorter_weights[next_program_chr] = i
    print(f"sorter_weights: {sorter_weights}")

total_distance = calculate_distance(rearanged_program_str, waypoints_str)
print(f'Total distance: {total_distance}')
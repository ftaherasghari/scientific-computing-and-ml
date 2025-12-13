import numpy as np
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


number_of_people = 10
number_of_floors = 100


# Define number of floors the elevator has to move
def distance():
    d = 0
    for i in range(number_of_people):
        d += np.absolute(x[0, i] - x[1, i - 1]) + np.absolute(x[0, i] - x[1, i])
    return d - np.absolute(x[0, 0] - x[1, -1]) + x[0, 0]


# Defining initial and final positions of people
x = np.empty([2, number_of_people], float)

for i in range(number_of_people):
    x[0, i] = random.randrange(1, number_of_floors + 1)
    x[1, i] = random.randrange(1, number_of_floors + 1)
    while x[1, i] == x[0, i]:
        x[1, i] = random.randrange(1, number_of_floors + 1)

D = distance()
print(x)
print("Distance is D = ", D)


# Save the components of array x on an array y for future use.
y = np.empty([2, number_of_people], float)
y[0, :] = x[0, :]
y[1, :] = x[1, :]


Tmax = 10.0
Tmin = 1e-2
tau = 1e4


def positive_swaps(Tmax, Tmin, tau):

    x[0, :] = y[0, :]
    x[1, :] = y[1, :]

    D = distance()

    t1 = [0]
    D1 = [D]

    t = 0
    T = Tmax
    while T > Tmin:

        # Cooling
        t += 1
        T = Tmax * np.exp(-t / tau)

        # Choose two people to swap and make sure they are distinct
        i, j = random.randrange(number_of_people), random.randrange(number_of_people)
        oldD = D
        while i == j:
            j = random.randrange(number_of_people)

        x[0, j], x[0, i] = x[0, i], x[0, j]
        x[1, j], x[1, i] = x[1, i], x[1, j]

        D = distance()

        if D > oldD:
            x[0, j], x[0, i] = x[0, i], x[0, j]
            x[1, j], x[1, i] = x[1, i], x[1, j]
            D = oldD
        D1.append(D)
        t1.append(t)

    t2 = np.array(t1)
    D2 = np.array(D1)

    fig = plt.figure()
    plt.title("Positive Swaps")
    ax = fig.add_subplot(111)
    ax.plot(t2, D2)
    fig.savefig("positive_swaps_simplified.png", dpi=300)
    print("accepting only the positive swaps D = ", D)


# Annealing Algorithm
def annealing_algorithm(Tmax, Tmin, tau):

    x[0, :] = y[0, :]
    x[1, :] = y[1, :]

    D = distance()

    t1 = [0]
    D1 = [D]

    t = 0
    T = Tmax
    while T > Tmin:

        # Cooling
        t += 1
        T = Tmax * np.exp(-t / tau)

        # Choose two people to swap and make sure they are distinct
        i, j = random.randrange(number_of_people), random.randrange(number_of_people)
        oldD = D

        while i == j:
            j = random.randrange(number_of_people)

        x[0, j], x[0, i] = x[0, i], x[0, j]
        x[1, j], x[1, i] = x[1, i], x[1, j]

        D = distance()
        deltaD = D - oldD

        if random.random() > np.exp(-deltaD / T):
            x[0, j], x[0, i] = x[0, i], x[0, j]
            x[1, j], x[1, i] = x[1, i], x[1, j]
            D = oldD

        D1.append(D)
        t1.append(t)

    t2 = np.array(t1)
    D2 = np.array(D1)

    fig = plt.figure()
    plt.title("Annealing Algorithm")
    ax = fig.add_subplot(111)
    ax.plot(t2, D2)
    fig.savefig("annealing_algorithm_simplified.png", dpi=300)

    print("using annealing algorithm D = ", D)


positive_swaps(Tmax, Tmin, tau)

annealing_algorithm(Tmax, Tmin, tau)

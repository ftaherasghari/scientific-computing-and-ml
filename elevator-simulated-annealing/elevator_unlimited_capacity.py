# Project 1 -- Fatemeh Taherasghari

import numpy as np
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import statistics


number_of_people = 10
number_of_floors = 100

# Define distance
def distance():
    d = x[0]
    for i in range(1, 2 * number_of_people):
        d += np.absolute(x[i] - x[i - 1])
    return d


# Defining initial and final positions of people
x = np.empty([2 * number_of_people], float)

for i in range(2 * number_of_people):
    x[i] = random.randrange(number_of_floors)

    if i % 2 == 1:
        while x[i] == x[i - 1]:
            x[i] = random.randrange(number_of_floors)

D = distance()

# This part is just to show the locations (xi) and destinations (xf) separately. And show the initial order of stops.
xi, xf = np.empty([number_of_people], float), np.empty([number_of_people], float)

for i in range(0, 2 * number_of_people, 2):
    xi[i // 2], xf[i // 2] = x[i], x[i + 1]

print("locations of people are")
print(xi)
print("destinations of people are")
print(xf)
print("The order of stops is", x)
print("Distance is D = ", D)


# I store the components of x in array y for future use.
y = np.empty([len(x)], float)
y[:] = x[:]

# Annealing parameters
Tmax = 10.0
Tmin = 1e-2
tau = 1e4


# Accepting positive swaps
def positive_swaps(Tmin, Tmax, tau):

    x[:] = y[:]
    D = distance()

    t = 0
    T = Tmax

    t1 = [0]
    D1 = [D]

    while T > Tmin:

        # Cooling
        t0 = t
        T0 = T
        t += 1
        T = Tmax * np.exp(-t / tau)

        # Choose two stops to swap and make sure they are distinct
        i, j = random.randrange(2 * number_of_people), random.randrange(2 * number_of_people)
        oldD = D
        while i == j:
            j = random.randrange(2 * number_of_people)

        # Make sure to pick up each person before dropping them off
        if i % 2 == 0 and j % 2 == 0 and i + 1 > j and j + 1 > i:
            x[j], x[i] = x[i], x[j]
        elif i % 2 == 1 and j % 2 == 0 and i - 1 < j and j + 1 > i:
            x[j], x[i] = x[i], x[j]
        elif i % 2 == 0 and j % 2 == 1 and i + 1 > j and j - 1 < i:
            x[j], x[i] = x[i], x[j]
        elif i % 2 == 1 and j % 2 == 1 and i - 1 < j and j - 1 < i:
            x[j], x[i] = x[i], x[j]
        else:
            t, T = t0, T0

        D = distance()

        if D > oldD:
            x[j], x[i] = x[i], x[j]
            D = oldD
        t1.append(t)
        D1.append(D)

    D2 = np.array(D1, float)
    t2 = np.array(t1, float)

    fig = plt.figure()
    plt.title("Positive Swaps")
    plt.plot(t2, D2)
    fig.savefig("positive_swaps.png", dpi=300)
    print("accepting only the positive swaps D = ", D)


# Annealing Algorithm
def annealing_algorithm(Tmin, Tmax, tau):

    x[:] = y[:]
    D = distance()

    Dmin = D
    z = np.empty([len(x)], float)
    z[:] = y[:]

    t = 0
    T = Tmax

    t1 = [0]
    D1 = [D]
    while T > Tmin:

        # Cooling
        t0 = t
        T0 = T
        t += 1
        T = Tmax * np.exp(-t / tau)

        # Choose two stops to swap and make sure they are distinct
        i, j = random.randrange(2 * number_of_people), random.randrange(2 * number_of_people)
        oldD = D
        while i == j:
            j = random.randrange(2 * number_of_people)

        if i % 2 == 0 and j % 2 == 0 and i + 1 > j and j + 1 > i:
            x[j], x[i] = x[i], x[j]
            D = distance()
            deltaD = D - oldD
            if random.random() > np.exp(-deltaD / T):
                x[j], x[i] = x[i], x[j]
                D = oldD
            D1.append(D)
            t1.append(t)

        elif i % 2 == 1 and j % 2 == 0 and i - 1 < j and j + 1 > i:
            x[j], x[i] = x[i], x[j]
            D = distance()
            deltaD = D - oldD
            if random.random() > np.exp(-deltaD / T):
                x[j], x[i] = x[i], x[j]
                D = oldD
            D1.append(D)
            t1.append(t)

        elif i % 2 == 0 and j % 2 == 1 and i + 1 > j and j - 1 < i:
            x[j], x[i] = x[i], x[j]
            D = distance()
            deltaD = D - oldD
            if random.random() > np.exp(-deltaD / T):
                x[j], x[i] = x[i], x[j]
                D = oldD
            D1.append(D)
            t1.append(t)

        elif i % 2 == 1 and j % 2 == 1 and i - 1 < j and j - 1 < i:
            x[j], x[i] = x[i], x[j]
            D = distance()
            deltaD = D - oldD
            if random.random() > np.exp(-deltaD / T):
                x[j], x[i] = x[i], x[j]
                D = oldD
            D1.append(D)
            t1.append(t)

        else:
            t, T = t0, T0

        if D <= Dmin:
            Dmin = D
            z[:] = x[:]

    D2 = np.array(D1, float)
    t2 = np.array(t1, float)

    fig = plt.figure()
    plt.title("Annealing Algorithm")
    plt.plot(t2, D2)
    fig.savefig("annealing_algorithm.png", dpi=300)

    print("using annealing algorithm D = ", D)
    print(
        "the minimum value for distance in the dataset is D = ",
        Dmin,
        ", which corresponds to the following order of stops:",
    )
    print(z)


# Making the distribution plot:
x[:] = y[:]
D = distance()
D1 = [D]

n = 0
while n < 9999:

    n += 1

    i, j = random.randrange(2 * number_of_people), random.randrange(2 * number_of_people)

    while i == j:
        j = random.randrange(2 * number_of_people)

    if i % 2 == 0 and j % 2 == 0 and i + 1 > j and j + 1 > i:
        x[j], x[i] = x[i], x[j]
        D = distance()
        D1.append(D)
    elif i % 2 == 1 and j % 2 == 0 and i - 1 < j and j + 1 > i:
        x[j], x[i] = x[i], x[j]
        D = distance()
        D1.append(D)
    elif i % 2 == 0 and j % 2 == 1 and i + 1 > j and j - 1 < i:
        x[j], x[i] = x[i], x[j]
        D = distance()
        D1.append(D)
    elif i % 2 == 1 and j % 2 == 1 and i - 1 < j and j - 1 < i:
        x[j], x[i] = x[i], x[j]
        D = distance()
        D1.append(D)
    else:
        n -= 1

D2 = np.array(D1, float)
print("median of distance 10000 random paths is", statistics.median(D2))


# Distribution plot
fig = plt.figure()
ax = fig.add_subplot(111)
markers_on = [statistics.median(D2)]
ax.hist(D2, bins=50)
ax.set_title(distance)
fig.tight_layout()
fig.savefig("distance_distribution.png", dpi=300)
plt.close(fig)


positive_swaps(Tmin, Tmax, tau)

annealing_algorithm(Tmin, Tmax, tau)

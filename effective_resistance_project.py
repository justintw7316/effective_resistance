def compute_x_resistance(N: int, R1: float, R2: float) -> list[float]:
    """
    Computes resistance X_k for when k = 0, 1, 2 ... N
        where X[k] = equivalent resistance between the top and bottom nodes at rung k
    
    Recurrence relation:
    X[N] = R2 <- base case
    X[k] = R2(2R1 + X[k+1]) / (R2 + 2R1 + X[k+1])
    """
    # creating a list to store all effective resistances
    X = [0.0] * (N)

    # base case
    X[N - 1] = R2

    # setting the initial computation direction to the left
    k = N - 2

    # iterating through all the rungs
    while k >= 0:
        numerator = R2 * (2 * R1 + X[k + 1])
        denominator = R2 + 2 * R1 + X[k + 1]
        X[k] = numerator / denominator
        k -= 1
    
    return X

def compute_z_voltage(V0: float, N: int, R1: float, R2: float, X: list) -> list[float]:
    """
    Computes the voltage drops on each rung
        where z_{k} = voltage drop between the top and bottom nodes at rung k

    Recurrence relation:
    Z_{k} = Z{k-1} * (X_{k}) / (2R1 + X_{k})
    """
    # creating a list to store all voltage drops
    Z = [0.0] * (N)

    # base case
    Z[0] = V0

    # starting iteration position
    k = 1

    # iterating through all the rungs from the left (0) to right (N)
    while k < N:
        Z[k] = Z[k - 1] * (X[k]) / (2 * R1 + X[k])
        k += 1

    return Z

def main():
    # collecting user input values
    N_rungs = input("Enter the number of rungs: ")
    R_1 = input("Enter the value of R1 (horizontal resistance): ")
    R_2 = input("Enter the value of R2 (vertical resistance): ")
    V_0 = input("Enter the value of initial voltage: ")

    # storing user input values in the correct data type
    N = int(N_rungs)
    R1 = float(R_1)
    R2 = float(R_2)
    V0 = float(V_0)

    # printing the list of X_k resistances
    X_k = compute_x_resistance(N, R1, R2)
    print(f"The values of X_k resistance values for each rung starting from rung 1 are: {X_k}")

    # printing the list of Z_k voltage drops
    Z_k = compute_z_voltage(V0, N, R1, R2, X_k)
    print(f"The values of Z_k voltage drop values for each rung starting from rung 1 are: {Z_k}")

    # determining whether the difference between each rung is linear/exponential/power-law
    

if __name__ == "__main__":
    main()
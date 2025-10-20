import numpy as np

def solve_mdp_and_find_policy():

    # --- 1. Define MDP Parameters and Hyperparameters ---

    # Number of states (S0, S1, S2, S3)
    num_states = 4

    # Hyperparameters
    gamma = 0.9   # Discount factor
    x = 0.25
    y = 0.25
    epsilon = 0.0001 # Stopping condition threshold

    # Initialize the Value Function V_k for all states to 0
    # V[0] corresponds to V(S0), V[1] to V(S1), etc.
    V = np.zeros(num_states)

    # Define the Reward Function R(s)
    # R = [R(S0), R(S1), R(S2), R(S3)]
    R = np.array([0.0, 0.0, 1.0, 10.0])

    # --- 2. Define the Transition Probabilities T(S, a, S') ---

    
    T = np.zeros((3, num_states, num_states))

    # Transitions for action a0 (index 0)
    T[0, 1, 1] = 1 - x  # S1 -> S1
    T[0, 1, 3] = x      # S1 -> S3
    T[0, 2, 0] = 1 - y  # S2 -> S0
    T[0, 2, 3] = y      # S2 -> S3
    T[0, 3, 0] = 1.0    # S3 -> S0

    # Transitions for action a1 (index 1)
    T[1, 0, 1] = 1.0    # S0 -> S1

    # Transitions for action a2 (index 2)
    T[2, 0, 2] = 1.0    # S0 -> S2

    # Define the set of available actions for each state
    actions_per_state = {
        0: [1, 2],  # In S0, actions a1, a2 are possible
        1: [0],     # In S1, action a0 is possible
        2: [0],     # In S2, action a0 is possible
        3: [0]      # In S3, action a0 is possible
    }

    # --- 3. Run the Value Iteration Algorithm ---
    
    iteration = 0
    while True:
        iteration += 1
        V_prev = V.copy()
        
        max_change = 0

        for s in range(num_states):
            
            q_values = []
            for a in actions_per_state[s]:
                expected_future_value = np.dot(T[a, s, :], V_prev)
                q_values.append(R[s] + gamma * expected_future_value)
            
            V[s] = max(q_values)
            

            max_change = max(max_change, abs(V[s] - V_prev[s]))

        if max_change < epsilon:
            break

    # --- 4. Print the Optimal Value Function ---
    print(f"Convergence reached after {iteration} iterations.")
    print("-" * 40)
    print("Optimal Value Function (V*):")
    for s in range(num_states):
        print(f"  V*(S{s}) = {V[s]:.4f}")
        
    # --- 5. Extract and Print the Optimal Policy ---
    
    optimal_policy = {}
    action_names = ['a0', 'a1', 'a2']

    # For each state, find the action that maximizes the Q-value using the final V*
    for s in range(num_states):
        best_action = -1
        max_q_value = -float('inf')
        
        for a in actions_per_state[s]:
            expected_future_value = np.dot(T[a, s, :], V)
            current_q_value = R[s] + gamma * expected_future_value
            
            if current_q_value > max_q_value:
                max_q_value = current_q_value
                best_action = a
        
        optimal_policy[s] = best_action

    print("-" * 40)
    print("Optimal Policy (π*):")
    for s, a in optimal_policy.items():
        print(f"  π*(S{s}) = {action_names[a]}")


# Run the solver
solve_mdp_and_find_policy()
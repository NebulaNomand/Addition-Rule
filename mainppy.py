def prob_a_or_b(a, b, all_possible_outcomes):
    # probability of event a
    prob_a = len(a) / len(all_possible_outcomes)
    # probability of event b
    prob_b = len(b) / len(all_possible_outcomes)
    # intersection of events a and b
    inter = a.intersection(b)
    # probability of intersection
    prob_inter = len(inter) / len(all_possible_outcomes)
    # return final probability using inclusion-exclusion principle
    return prob_a + prob_b - prob_inter

# Rolling a die once and getting an even number or a number greater than 2
evens = {2, 4, 6}
greater_than_two = {3, 4, 5, 6}
all_possible_rolls = {1, 2, 3, 4, 5, 6}

# Call function for final result
print('Probability of getting an even number or a number greater than 2:')
print(prob_a_or_b(evens, greater_than_two, all_possible_rolls))

import sys
def ft_score_analytics() -> None:
    av = sys.argv
    ac = len(av)
    scores = []
    total = 0
    exep = 0

    print("=== Player Score Analytics ===")
    
    if ac == 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        for i in range(1, ac):
            count = 0
            try:
                count = int(av[i])
                scores.append(count)
            except ValueError:
                print(f"Invalid parameter: '{av[i]}'")
                exep = 1
        if exep == 1:
            print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        else:
            print(f"Scores processed: {scores}")
            print(f"Total players: {ac - 1}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / (ac - 1):.1f}")
            print(f"High score: {max(scores)}")
            print(f"Min score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")



ft_score_analytics()
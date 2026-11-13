
# GENERAL FORWARD CHAINING WITH PROOF

def forward_chaining(facts, rules, query):

    step = 1

    print("\n========== INITIAL FACTS ==========")

    for fact in sorted(facts):
        print(fact)

    print("\n========== PROOF STARTED ==========")

    while True:

        new_facts = set()

        for conditions, conclusion in rules:

            # Check whether all conditions are satisfied
            if all(condition in facts for condition in conditions):

                if conclusion not in facts and conclusion not in new_facts:

                    print("\nStep", step)

                    print("Rule applied:")
                    for condition in conditions:
                        print("  ", condition)

                    print("Therefore:")
                    print("  ", conclusion)

                    new_facts.add(conclusion)
                    step += 1

                    # Check whether query is proved
                    if conclusion == query:

                        print("\n========== RESULT ==========")
                        print("HENCE PROVED!")
                        print("Conclusion:", query)

                        return True

        # Stop if no new facts are generated
        if not new_facts:

            print("\n========== RESULT ==========")
            print("NOT PROVED!")
            print("Conclusion:", query)

            return False

        # Update knowledge base
        facts.update(new_facts)


# STEP 1: ENTER INITIAL FACTS

facts = set()

n = int(input("Enter number of initial facts: "))

print("\nEnter facts (Example: American Robert)")

for i in range(n):

    fact = input("Fact " + str(i+1) + ": ").strip()

    facts.add(tuple(fact.split()))


# STEP 2: ENTER RULES

rules = []

r = int(input("\nEnter number of rules: "))

print("\nEnter rules in this format:")
print("A x -> B x")
print("A x AND C x -> D x")

for i in range(r):

    rule = input("\nRule " + str(i+1) + ": ")

    left, right = rule.split("->")

    # Read conclusion
    conclusion = tuple(right.strip().split())

    # Read conditions
    conditions = []

    parts = left.strip().split("AND")

    for part in parts:

        conditions.append(tuple(part.strip().split()))

    rules.append((conditions, conclusion))


# STEP 3: ENTER QUERY

print("\nEnter the statement you want to prove.")

query = tuple(input("Query: ").strip().split())


# STEP 4: APPLY FORWARD CHAINING

forward_chaining(facts, rules, query)


print("name - ashmitha sasikumar | usn - 1WA24CS065")
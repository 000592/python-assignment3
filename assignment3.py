sandwich_orders=['hamburger','shawarma','panini','choripan','tuna']
finished_sandwiches=[]
for sandwich in sandwich_orders:
    print("I made your"+ sandwich+"sandwich")
    finished_sandwiches.append(sandwich)

    print("\nsandwiches that were made:")
    for sandwich in finished_sandwiches:
        print(sandwich)


sandwich_orders=['pastrami','panini','pastrami','hamburger','pastrami','shawarma','choripan','tuna']
finished_sandwiches=[]
print("sorry,the deli has run out of pastrami")
while'pastrami' in sandwich_orders:
        sandwich_orders.remove('pastrami')
        for sandwich in sandwich_orders:
            print("i made your sandwich.")
            finished_sandwiches.append(sandwich)

            print("\nSandwiches that were made:")
            for sandwich in finished_sandwiches:
                print(sandwich)
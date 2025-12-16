import heapq

def minimize_cable_cost(cables):
    if len(cables) <= 1:
        return 0
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    
    while len(heap) > 1:
        first_cable = heapq.heappop(heap)
        second_cable = heapq.heappop(heap)
        
        connection_cost = first_cable + second_cable
        total_cost += connection_cost
        
        heapq.heappush(heap, connection_cost)
    
    return total_cost


def minimize_cable_cost_verbose(cables):
    if len(cables) <= 1:
        print("Немає необхідності об'єднувати кабелі")
        return 0
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    step = 1
    
    print(f"\nПочаткові кабелі: {cables}")
    print(f"Стан купи: {heap}\n")
    
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        cost = first + second
        total_cost += cost
        
        print(f"Крок {step}:")
        print(f"  Об'єднуємо кабелі: {first} + {second} = {cost}")
        print(f"  Вартість цього об'єднання: {cost}")
        print(f"  Накопичена вартість: {total_cost}")
        
        heapq.heappush(heap, cost)
        print(f"  Стан купи після: {sorted(heap)}")
        print()
        
        step += 1
    
    print("=" * 60)
    print(f"РЕЗУЛЬТАТ: Мінімальна вартість = {total_cost}\n")

    return total_cost


print("\nПРИКЛАД 1: Базовий випадок")
cables1 = [4, 3, 2, 6]
result1 = minimize_cable_cost_verbose(cables1)

print("\n\nПРИКЛАД 2: Більший набір кабелів")
cables2 = [1, 2, 3, 4, 5, 6, 7]
result2 = minimize_cable_cost_verbose(cables2)


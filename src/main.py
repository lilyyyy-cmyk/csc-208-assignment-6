from Registrar import Registrar
from timeit import timeit
from Registrar import Registrar as RegistrarDict
from Registrar_List import Registrar as RegistrarList
import matplotlib.pyplot as plt 


# run your experiments here!

def run_experiment(N, Registrar):
    registrar = Registrar()

    for i in range(N):
        student = registrar.create_student(i, "Phosphophyllite")

    best_id = 0
    avg_id = N // 2
    worst_id = N - 1
    trials = 1000

    def best_case():
        registrar.student_exists(best_id)
    
    def avg_case():
        registrar.student_exists(avg_id)

    def worst_case():
        registrar.student_exists(worst_id)
        
    best_time = timeit(best_case, number=trials) / trials
    avg_time = timeit(avg_case, number=trials) / trials
    worst_time = timeit(worst_case, number=trials) / trials

    print(f"N = {N}")
    print(f"best time = {best_time}")
    print(f"average time = {avg_time}")
    print(f"worst time = {worst_time}")

    return N, best_time, avg_time, worst_time

def main():
    list_results = []
    dict_results = []

    for name, cls, results in [("LIST", RegistrarList, list_results), 
                      ("DICT", RegistrarDict, dict_results)]:
        print(f"\n--- {name} ---")
        print("N, best_case, average_case, worst_case")
        for i in range(1000, 1_000_001, 10000):
            result = run_experiment(i, cls)
            results.append(result)
    
    return list_results, dict_results

print("LIST")
print(run_experiment(1000, RegistrarList))
print("DICT")
print(run_experiment(1000, RegistrarDict))

list_data, dict_data = main()

Ns = [x[0] for x in list_data]
best = [x[1] for x in list_data]
avg = [x[2] for x in list_data]
worst = [x[3] for x in list_data]

plt.figure()
plt.plot(Ns, best, label="Best")
plt.plot(Ns, avg, label="Average")
plt.plot(Ns, worst, label="Worst")
plt.title("List Registrar Performance")
plt.xlabel("N")
plt.ylabel("Time")
plt.legend()
plt.show()

Ns = [x[0] for x in dict_data]
best = [x[1] for x in dict_data]
avg = [x[2] for x in dict_data]
worst = [x[3] for x in dict_data]

plt.figure()
plt.plot(Ns, best, label="Best")
plt.plot(Ns, avg, label="Average")
plt.plot(Ns, worst, label="Worst")
plt.title("Dict Registrar Performance")
plt.xlabel("N")
plt.ylabel("Time")
plt.legend()
plt.show()

Ns = [x[0] for x in list_data]
list_worst = [x[3] for x in list_data]
dict_worst = [x[3] for x in dict_data]

plt.figure()
plt.plot(Ns, list_worst, label="List Worst")
plt.plot(Ns, dict_worst, label="Dict Worst")
plt.title("Worst Case: List vs Dict")
plt.xlabel("N")
plt.ylabel("Time")
plt.legend()
plt.show()

if __name__ == "__main__":
    main()
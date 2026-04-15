from Registrar import Registrar
from timeit import timeit
from Registrar import Registrar as RegistrarDict
from Registrar_List import Registrar as RegistrarList


# run your experiments here!

def run_experiment(N, registrar):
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
    for name, cls in [("LIST", RegistrarList), ("DICT", RegistrarDict)]:
        print(f"\n--- {name} ---")
        print("N, best_case, average_case, worst_case")
        for i in range(1000, 1_000_001, 10000):
            run_experiment(i, cls)

print("LIST")
print(run_experiment(1000, RegistrarList))
print("DICT")
print(run_experiment(1000, RegistrarDict))

if __name__ == "__main__":
    main()
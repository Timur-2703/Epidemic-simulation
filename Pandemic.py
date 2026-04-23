import random
import matplotlib.pyplot as plt 

class Person:
    """Represents a person in the epidemic simulation."""

    def __init__(self, age, status, health = 100):
        """Initialize a person with age, health status and HP."""
        self.health = health 
        self.age = age
        self.status = status

class Virus:
    def __init__(self, contagiousness, mortality_rate):
        self.contagiousness = contagiousness
        self.mortality_rate = mortality_rate

class Simulation:
    def __init__(self, people, virus):
        self.people = people
        self.virus = virus
        self.vaccine_progress = 0
        self.day = 0

    def simulate_day(self):
        """Simulate one day: spread virus, apply damage, vaccinate."""

        self.day += 1    

        if self.day > 10:
            self.vaccine_progress += 0.3

        if self.vaccine_progress >= 20:
            for person in self.people:
                if person.status == 'infected' and person.health > 20:
                    person.health += 20
                    if person.health > 100:
                        person.health = 100
                        person.status = 'recovered'

        for person in self.people:
            if person.status == 'infected':
                contacts = random.sample(self.people, 3)
                for other_person in contacts:
                    if other_person.status == 'healthy' and random.random() < self.virus.contagiousness:
                        other_person.status = 'infected'
                

                age_factor = 1 + (person.age - 30) / 100
                person.health -= (self.virus.mortality_rate * person.health + 3) * age_factor

                if person.health <= 0:
                    person.status = 'dead'
                
                elif random.random() < 0.2:
                    person.status = 'recovered'
                    person.health += 15
                    

# Пример использования
people = [Person(age=random.randint(1, 85), status='healthy') for _ in range(10000)]
people[0].status = 'infected'
people[1].status = 'infected'
simulation = Simulation(people, Virus(contagiousness=0.3, mortality_rate=0.4))

days_list = []
healthy_list = []
infected_list = []
recovered_list = []
dead_list = []

for day in range(100):
    simulation.simulate_day()

    healthy = sum(1 for p in people if p.status == 'healthy')
    infected = sum(1 for p in people if p.status == 'infected')
    recovered = sum(1 for p in people if p.status == 'recovered')
    dead = sum(1 for p in people if p.status == 'dead')
    vaccine_people = sum(1 for p in people if p.status == 'infected' and p.health > 20)

    days_list.append(day+1)
    healthy_list.append(healthy)
    infected_list.append(infected)
    recovered_list.append(recovered)
    dead_list.append(dead)

    print(f'День {day+1}: Здоровые: {healthy}, Инфицированные: {infected}, Выздоровевшие: {recovered}, Умершие: {dead}, Вакцинированные: {vaccine_people}')
    if infected == 0:
        break

plt.plot(days_list, infected_list, label='Infected')
plt.plot(days_list, dead_list, label='Dead')
plt.plot(days_list, healthy_list, label='Healthy')
plt.plot(days_list, recovered_list, label='Recovered')
plt.legend()
plt.title('Epidemic Simulation (SIR Model)')
plt.xlabel('Days')
plt.ylabel('Population')
plt.grid(True)
plt.savefig('epidemic_chart.png')
plt.show()
    

    
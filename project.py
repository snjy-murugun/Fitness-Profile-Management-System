from tabulate import tabulate

users_list = []

class User:
    user_id_counter = 1
    def __init__(self,name,age,h,w,gender):
        self.user_id = User.user_id_counter
        User.user_id_counter += 1
        self.name = name
        self.age = age
        self.h = h
        self.w = w
        self.gender = gender

    def get_details(self):
        print()
        print("***** U S E R  D E T A I L S *****")
        print()
        print("User Id :",self.user_id)
        print("User Name :", self.name)
        print("Age :", self.age)
        print("Height (cm) : ", self.h)
        print("Weight (kg) : ", self.w)
        print("Gender : ", self.gender)

    def to_dict(self):
        return {"user_id":self.user_id,"user_name":self.name,"age":self.age,"height":self.h,"weight":self.w,"gender":self.gender}

class view_users_list:
    def display_userlist(self):
        if not users_list:
            print("\nNo users")
        else:
            print("\n_________________________________________All users_________________________________________")
            print(tabulate(users_list,headers="keys",tablefmt="grid"))


class BMI:
    def __init__(self,user):
        self.user = user
    def cal_bmi(self):
        high = self.user.h/100
        high_s = high ** 2
        bmi = self.user.w/high_s
        return bmi

class Calories:
    def __init__(self,user):
        self.user = user
    def cal_calories(self):
        if self.user.gender.lower() == 'male':
            bmr_m = 88.362 + (13.397 * self.user.w) + (4.799 * self.user.h) - (5.677 * self.user.age)
            return bmr_m
        else:
            bmr_w = 447.593 + (9.247 * self.user.w) + (3.098 * self.user.h) - (4.330 * self.user.age)
            return bmr_w

class Body_fat:
    def __init__(self,user,bmi):
        self.user = user
        self.bmi = bmi
    def cal_bodyfat(self):
        if self.user.gender.lower() == 'male':
            fat_m = ((1.20 * self.bmi.cal_bmi()) + (0.23 * self.user.age) - 16.2)
            return fat_m
        else:
            fat_w = ((1.20 * self.bmi.cal_bmi()) + (0.23 * self.user.age) - 5.4)
            return fat_w

class physical_test:
    def __init__(self,push,pull,situp,plank):
        self.push = push
        self.pull = pull
        self.situp = situp
        self.plank = plank

    def Fitness_score(self):

        push_l = [(0, 10, 1), (11, 20, 2), (21, 30, 3), (31, 40, 4), (41, 1000, 5)]
        pull_l = [(0, 2, 1), (3, 5, 2), (6, 8, 3), (9, 11, 4), (12, 1000, 5)]
        situps_l = [(0, 20, 1), (21, 30, 2), (31, 40, 3), (41, 50, 4), (51, 1000, 5)]
        plank_l = [(0, 30, 1), (31, 60, 2), (61, 90, 3), (91, 120, 4), (121, 1000, 5)]

        ranges = [(4.5, 5.0, "Excellent physical fitness"), (3.5, 4.4, "Good physical fitness"),
                  (2.5, 3.4, "Average physical fitness"),
                  (1.5, 2.4, "Below average physical fitness"), (1.0, 1.4, "Poor physical fitness")]

        fitness_score = 0

        for low, high, score in push_l:
            if low <= self.push <= high:
                fitness_score += (score)
        for low, high, score in pull_l:
            if low <= self.pull <= high:
                fitness_score += (score)
        for low, high, score in situps_l:
            if low <= self.situp <= high:
                fitness_score += (score)
        for low, high, score in plank_l:
            if low <= self.plank <= high:
                fitness_score += (score)

        fitness_score = (fitness_score / 4)

        for low, high, level in ranges:
            if low <= fitness_score <= high:
                return fitness_score,level

class overall_health_socre:
        def __init__(self,user,bmi,calories,body_fat,physical_test):
            self.user = user
            self.bmi = bmi
            self.calories = calories
            self.body_fat = body_fat
            self.physical_test = physical_test

        def normalizer(self,val,min_range,max_range):
            return max(0,min(1,(val - min_range) / (max_range - min_range)) )

        def health_score(self):
            bmi_val = self.bmi.cal_bmi()
            bmi_norm = self.normalizer(bmi_val,18.5,24.9)


            cal_val = self.calories.cal_calories()
            cal_norm = self.normalizer(cal_val,1200,2500)


            fat_val = self.body_fat.cal_bodyfat()
            if self.user.gender.lower() == 'male':
                fat_norm = self.normalizer(fat_val,10,20)
            else:
                fat_norm = self.normalizer(fat_val,20,30)

            fitness_val = self.physical_test.Fitness_score()[0]
            fitness_norm = (fitness_val / 5) * 2

            health_score_value = (((bmi_norm) + (cal_norm) + (fat_norm) + (fitness_norm) )/ 4 ) * 100

            return f"{health_score_value:.2f}"

class diet_table:

    headers = ["Intakes", "Calories", "Proteins (g)", "Fats (g)", "Carbs (g)"]

    def uw_tbl(self):
        underweight_data = [
            ["2 boiled eggs", 140, 12, 10, 0],
            ["2 slices of whole-grain bread", 160, 6, 2, 30],
            ["1 banana", 105, 1, 0, 27],
            ["1 handful of roasted peanuts", 166, 7, 14, 6],
            ["1 glass of milk", 103, 8, 5, 12],
            ["1 cup rice", 205, 4, 0, 45],
            ["1 cup sambar", 150, 6, 5, 20],
            ["1 cup potato fry", 150, 2, 8, 18],
            ["1 cup curd", 150, 8, 8, 6],
            ["1 sweet potato (boiled)", 112, 2, 0, 26],
            ["1 glass of buttermilk", 99, 8, 2, 12],
            ["2 chapatis", 120, 4, 2, 24],
            ["1 cup dal", 150, 9, 5, 20],
            ["1 cup mixed vegetable curry", 130, 2, 6, 16],
            ["1 glass of milk with turmeric", 150, 8, 5, 12],
            ["Grilled chicken (100g)", 165, 31, 3.6, 0]
        ]

        print("\n**Underweight Diet Plan**")
        print(tabulate(underweight_data, headers=self.headers, tablefmt="grid"))

    def fit_tbl(self):
        fit_data = [
            ["2 idlis", 120, 4, 2, 22],
            ["1 cup sambar", 150, 6, 5, 20],
            ["1 tbsp coconut chutney", 50, 1, 4, 3],
            ["1 banana", 105, 1, 0, 27],
            ["1 glass of tender coconut water", 46, 0, 0, 10],
            ["1 cup rice", 205, 4, 0, 45],
            ["1 cup rasam", 100, 2, 3, 15],
            ["1 cup cabbage poriyal", 120, 3, 5, 10],
            ["1 cup curd", 150, 8, 8, 6],
            ["1 handful of roasted chana", 150, 7, 5, 15],
            ["1 glass of lemon water", 10, 0, 0, 3],
            ["2 ragi rotis", 200, 6, 3, 35],
            ["1 cup dal", 150, 9, 5, 20],
            ["1 cup spinach curry", 100, 4, 5, 10],
            ["1 glass of buttermilk", 99, 8, 2, 12],
            ["Boiled egg (1)", 70, 6, 5, 0]
        ]

        print("\n**Fit/Normal Diet Plan**")
        print(tabulate(fit_data, headers=self.headers, tablefmt="grid"))

    def ow_tbl(self):
        overweight_data = [
            ["1 ragi dosa", 150, 5, 3, 25],
            ["1 tbsp tomato chutney", 30, 1, 2, 3],
            ["1 cucumber (sliced)", 16, 1, 0, 4],
            ["1 glass of jeera water", 0, 0, 0, 0],
            ["1 cup brown rice", 215, 5, 2, 45],
            ["1 cup rasam", 100, 2, 3, 15],
            ["1 cup spinach masiyal", 120, 4, 5, 10],
            ["1 handful of roasted peanuts", 166, 7, 14, 6],
            ["1 glass of lemon water", 10, 0, 0, 3],
            ["1 cup millet porridge", 150, 5, 3, 25],
            ["1 cup vegetable curry", 120, 3, 5, 10],
            ["1 glass of jeera water", 0, 0, 0, 0],
            ["Grilled fish (100g)", 150, 25, 5, 0]
        ]

        print("\n**Overweight Diet Plan**")
        print(tabulate(overweight_data, headers=self.headers, tablefmt="grid"))

class workout_plan:

    def __init__(self,physical_test):
        self.physical_test = physical_test

    def plan(self):
        f = self.physical_test.Fitness_score()[0]
        if 1 <= f < 3:
            plan = """
        ************************** Beginner Workout Plan **************************

        1. Push-ups: Perform standard push-ups. If too difficult, do knee push-ups.
           - Sets/Reps: 3 sets of 5–8 reps.

        2. Assisted Pull-ups: Use a resistance band or chair for assistance. Focus on controlled movement.
           - Sets/Reps: 3 sets of 3–5 reps.

        3. Sit-ups: Lie on your back, bend knees, and lift your upper body to touch your knees.
           - Sets/Reps: 3 sets of 10–15 reps.

        4. Plank: Hold a plank position on your elbows and toes. Keep your body straight.
           - Sets/Reps: 3 sets of 20–30 seconds.

        5. Squats: Stand with feet shoulder-width apart, lower your body until thighs are parallel.
           - Sets/Reps: 3 sets of 10–12 reps.

        6. Glute Bridges: Lie on your back, lift your hips while squeezing your glutes.
           - Sets/Reps: 3 sets of 12–15 reps.

        7. Mountain Climbers: In a plank position, alternate bringing knees to chest quickly.
           - Sets/Reps: 3 sets of 20 reps.

        ************************** Weekly Schedule **************************

        - Monday: Push-ups, Sit-ups, Plank
        - Tuesday: Squats, Glute Bridges, Mountain Climbers
        - Wednesday: Rest or Light Stretching
        - Thursday: Assisted Pull-ups, Sit-ups, Plank
        - Friday: Push-ups, Squats, Glute Bridges
        - Saturday: Full-Body Stretching or Yoga
        - Sunday: Rest
        """
        elif 3 <= f <= 4:
            plan = """
        ************************** Intermediate Workout Plan **************************

        1. Push-ups: Perform standard push-ups. Add variations like wide-arm or diamond push-ups.
           - Sets/Reps: 3 sets of 10–15 reps.

        2. Pull-ups: Use a pull-up bar. Focus on full range of motion.
           - Sets/Reps: 3 sets of 5–8 reps.

        3. Sit-ups: Add a twist at the top to engage obliques (Russian twists).
           - Sets/Reps: 3 sets of 20–25 reps.

        4. Plank: Hold a plank position. Add shoulder taps or leg lifts for variation.
           - Sets/Reps: 3 sets of 1–1.5 minutes.

        5. Lunges: Step forward with one leg, lower your body until both knees are at 90 degrees.
           - Sets/Reps: 3 sets of 10 reps.

        6. Superman Hold: Lie on your stomach, lift arms and legs off the ground, and hold.
           - Sets/Reps: 3 sets of 20–30 seconds.

        7. Burpees: Combine a squat, push-up, and jump into one fluid movement.
           - Sets/Reps: 3 sets of 10–12 reps.

        ************************** Weekly Schedule **************************

        - Monday: Push-ups, Pull-ups, Plank
        - Tuesday: Lunges, Superman Hold, Burpees
        - Wednesday: Rest or Light Stretching
        - Thursday: Sit-ups, Pull-ups, Plank
        - Friday: Push-ups, Lunges, Burpees
        - Saturday: Full-Body Stretching or Yoga
        - Sunday: Rest
        """
        else:
            plan = """
        ************************** Advanced Workout Plan **************************

        1. Push-ups: Perform advanced variations like clap push-ups or weighted push-ups.
           - Sets/Reps: 4 sets of 20–25 reps.

        2. Pull-ups: Add weight using a belt or backpack. Focus on explosive pull-ups.
           - Sets/Reps: 4 sets of 8–12 reps.

        3. Sit-ups: Perform weighted sit-ups or hanging leg raises for added difficulty.
           - Sets/Reps: 4 sets of 30–40 reps.

        4. Plank: Hold a plank with leg lifts or side planks for core stability.
           - Sets/Reps: 4 sets of 2–3 minutes.

        5. Pistol Squats: Stand on one leg, lower your body until the other leg is parallel to the ground.
           - Sets/Reps: 3 sets of 6–8 reps.

        6. Dips: Use a sturdy chair or parallel bars for tricep dips.
           - Sets/Reps: 3 sets of 10–12 reps.

        7. Burpees with Push-up: Add a push-up to each burpee for extra intensity.
           - Sets/Reps: 3 sets of 15–20 reps.

        ************************** Weekly Schedule **************************

        - Monday: Push-ups, Pull-ups, Plank
        - Tuesday: Pistol Squats, Dips, Burpees with Push-up
        - Wednesday: Rest or Light Stretching
        - Thursday: Sit-ups, Pull-ups, Plank
        - Friday: Push-ups, Pistol Squats, Dips
        - Saturday: Full-Body Stretching or Yoga
        - Sunday: Rest
        """
        # Use textwrap to add left indentation

        return plan

class UserGoals:
    def __init__(self, user, bmi, fitness_score):
        self.user = user
        self.bmi = bmi
        self.fitness_score = fitness_score
        self.steps_goal = 10000  # Default daily steps goal
        self.steps_taken = 0  # Steps taken by the user
        self.set_goals()  # Set goals based on BMI and fitness score

    def set_goals(self):
        if self.bmi < 18.5:
            # Underweight: Goal to gain weight and improve fitness
            self.bmi_goal = 22  # Target BMI
            self.fitness_goal = 4.0  # Target fitness score
            self.steps_goal = 8000  # Lower steps goal for underweight users
        elif 18.5 <= self.bmi <= 24.9:
            # Normal: Goal to maintain weight and improve fitness
            self.bmi_goal = self.bmi  # Maintain current BMI
            self.fitness_goal = 5.0  # Target fitness score
            self.steps_goal = 10000  # Standard steps goal
        else:
            # Overweight: Goal to lose weight and improve fitness
            self.bmi_goal = 24.9  # Target BMI
            self.fitness_goal = 4.5  # Target fitness score
            self.steps_goal = 12000  # Higher steps goal for overweight users

    def update_steps(self, steps):
        self.steps_taken = steps
        self.check_goals()  # Check if goals are achieved after updating steps

    def check_goals(self):
        print("\n***** G O A L  C H E C K *****")
        if self.bmi >= self.bmi_goal:
            print(f"Congratulations! You've achieved your BMI goal of {self.bmi_goal}.")
        else:
            print(f"BMI Goal: {self.bmi_goal} (Current: {self.bmi})")

        if self.fitness_score >= self.fitness_goal:
            print(f"Congratulations! You've achieved your fitness score goal of {self.fitness_goal}.")
        else:
            print(f"Fitness Score Goal: {self.fitness_goal} (Current: {self.fitness_score})")

        if self.steps_taken >= self.steps_goal:
            print(f"Congratulations! You've achieved your daily steps goal of {self.steps_goal}.")
        else:
            print(f"Steps Goal: {self.steps_goal} (Current: {self.steps_taken})")

    def display_goals(self):
        print("\n***** Y O U R  G O A L S *****")
        print(f"Target BMI: {self.bmi_goal}")
        print(f"Target Fitness Score: {self.fitness_goal}")
        print(f"Daily Steps Goal: {self.steps_goal}")
        print(f"Steps Taken Today: {self.steps_taken}")
        print(f"Steps Remaining: {max(0, self.steps_goal - self.steps_taken)}")
        self.check_goals()


def main():

    while True:

        print("\n***** Health and Fitness Tracking System *****")
        print("1. Add New User")
        print("2. View All Users")
        print("3. Update and Progress Check")
        print("4. View Goals")
        print("5. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            h = int(input("Enter Height: "))
            w = int(input("Enter Weight: "))
            g = input("Enter Gender: ")

            user1 = User(name,age,h,w,g)
            user1.get_details()

            users_list.append(user1.to_dict())
            print("\nUser details added successfully")

            bmi_calculator = BMI(user1)
            bmi = bmi_calculator.cal_bmi()
            print("BMI Value : ", round(bmi, 2))

            calories_calculator = Calories(user1)
            calories = calories_calculator.cal_calories()
            print("Maintenance Calories : ", round(calories, 2))

            fat_calculator = Body_fat(user1, bmi_calculator)
            fats = fat_calculator.cal_bodyfat()
            print("Body Fat Percentage : ", round(fats, 2))

            pushups = int(input("How many push-up repetitions can you complete in a single set? : "))
            act = int(input("What is your activity level on a scale of 5? : "))
            pullups = int(input("How many pull-up repetitions can you perform in one set? : "))
            situps = int(input("How many sit-up repetitions can you achieve in a single set? : "))
            plank = int(input("How long can you maintain a plank position (in minutes)? : "))

            fitness_cal = physical_test(pushups, pullups, situps, plank)
            ft_cal = fitness_cal.Fitness_score()
            print(f"Your Fitness Score is: {ft_cal[0]} / 5.0 \nYour Fitness Status is : {ft_cal[1]}")

            health_score_val = overall_health_socre(user1, bmi_calculator, calories_calculator, fat_calculator,
                                                    fitness_cal)
            health = health_score_val.health_score()
            print("Your overall health and fitness score is :", health, "%")

            tbl = diet_table()
            if bmi < 18.5:
                tbl.uw_tbl()
            elif 18.5 <= bmi <= 24.9:
                tbl.fit_tbl()
            else:
                tbl.ow_tbl()

            w_plan = workout_plan(fitness_cal)
            plan_ins = w_plan.plan()
            print(plan_ins)

            user_goals = UserGoals(user1, bmi, ft_cal[0])
            user_goals.display_goals()

        elif choice == 2:
            disp = view_users_list()
            display_1 = disp.display_userlist()
            print(display_1)

        elif choice == 3:
            if not users_list:
                print("\nNo users found. Please add a user first.")
            else:
                steps = int(input("Enter the number of steps taken today: "))
                user_goals.update_steps(steps)

        elif choice == 4:
            # View Goals
            if not users_list:
                print("\nNo users found. Please add a user first.")
            else:
                user_goals.display_goals()  

        elif choice == 5:
            print("Bye Bye...!!")
            break


        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__" :
    main()


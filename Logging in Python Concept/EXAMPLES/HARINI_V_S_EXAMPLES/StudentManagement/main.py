import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path #helps to create and manage file and folder paths

# STEP 1: CREATE LOG DIRECTORY (CREATING LOGGER)

#Directory in which main.py is located
BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = BASE_DIR / "logs"  #creates a path pointing to the logs folder
LOG_DIR.mkdir(exist_ok = True) #creates the logs folder if it doesn't exists

#STEP 2: CREATE AND CONFIGURE LOGGER

logger = logging.getLogger("StudentManagement")

logger.setLevel(logging.DEBUG)

logger.propagate = False
#diables propagation
#prevents messages from being passed to parent logger
# which avoids duplicate output when using our own loggers

#STEP 3 CREATE FORMATTER

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S"
)

#STEP 4 CONSOLE HANDLER

console_handler = logging.StreamHandler()

console_handler.setLevel(logging.INFO)

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)

#STEP 5:FILE HANDLER

file_handler = RotatingFileHandler(
    LOG_DIR /"app.log",
    maxBytes = 1024 * 1024,
    backupCount=3,
    encoding="utf-8"
)

file_handler.setLevel(logging.DEBUG)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

#STEP 6: STUDENT DATABASE

#empty dictionary
students = {}

#STEP 7: REGISTER STUDENT

def register_student(student_id, name):
    logger.debug("Register function is called")

    if student_id in students:
        logger.warning("Duplicate student ID: %s", student_id)
        print("Student ID already exists")
        return
    
    students[student_id] = name

    logger.info("Student registered successfully. ID: %s", student_id)
    print("Student registered successfully")

#STEP 8: SEARCH STUDENT

def search_student(student_id):
    logger.debug("Searching student ID: %s", student_id)

    if(student_id in students):
        logger.info("Student found: %s", student_id)
        return students[student_id]
    else:
        logger.warning("Student not found: %s", student_id)
        return None

#STEP 9: SEARCH USING USER input

def get_student_by_input():
    try:
        student_id = int(input("Enter Student ID: "))

        result = search_student(student_id)

        if result is not None:
            print("Student name: ", result)

        else:
            print("Student not found")
    except ValueError:
        logger.exception("Invalid student ID entered") # records a message along with its traceback
        print("Please enter a valid numeric ID")

#STEP 10: MAIN MENU

def main():
    logger.info("Student management application started")

    while True:

        print("\n STUDENT MANAGEMNET SYSTEM")
        print("1) REGISTER STUDENT")
        print("2) SEARCH STUDENT")
        print("3) DISPLAY ALL STUDENTS")
        print("4) EXIT")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:

                student_id = int(input("Enter student id: "))
                name = input("Enter student name: ").strip()

                if not name:
                    logger.warning("Student name is empty")
                    print("student name cannot be empty")
                    continue

                register_student(student_id, name)
            elif choice ==2:
                get_student_by_input()

            elif choice ==3:
                logger.info("displaying all student records")

                if students:
                    for student_id, name in students.items():
                        print(student_id,"-",name)

                else:
                    print("No student records available")
            elif choice == 4:
                logger.info("Application closed by user")

                print("THANK YOU!")
                break
            else:
                logger.warning("Invalid menu option: %s", choice)
                print("Invalid choice")
        except ValueError:
            logger.exception("Invalid input entered in main menu")
            print("Please enter a valid numeric input")

        except Exception:
            logger.exception("Unexpected application error")
            print("An unexpected error occured")

#STEP 11: EXECUTE APPLICATION

if __name__ == "__main__":
    main()

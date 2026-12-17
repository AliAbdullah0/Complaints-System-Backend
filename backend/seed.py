
"""
seed.py
University Feedback and Complaint Management System
Seeds initial users, categories, departments and complaints.
"""

import asyncio
import bcrypt

from prisma_client import prisma, connect_db, disconnect_db


async def seed():

    await connect_db()

    try:

        # ==========================================
        # 1. SEED ADMIN
        # ==========================================

        admin_password = bcrypt.hashpw(
            b"admin123",
            bcrypt.gensalt()
        ).decode("utf-8")

        await prisma.user.upsert(
            where={"username": "admin"},
            data={
                "create": {
                    "username": "admin",
                    "password": admin_password,
                    "role": "staff",
                    "email": "admin@university.edu"
                },
                "update": {}
            }
        )

        print("Admin seeded")

        # ==========================================
        # 2. SEED STUDENTS
        # ==========================================

        students = [
            {
                "username": "student1",
                "password": "student123",
                "studentId": "STU2024001",
                "department": "Computer Science",
                "email": "student1@university.edu"
            },
            {
                "username": "student2",
                "password": "student123",
                "studentId": "STU2024002",
                "department": "Artificial Intelligence",
                "email": "student2@university.edu"
            },
            {
                "username": "student3",
                "password": "student123",
                "studentId": "STU2024003",
                "department": "Software Engineering",
                "email": "student3@university.edu"
            },
            {
                "username": "student4",
                "password": "student123",
                "studentId": "STU2024004",
                "department": "Computer Science",
                "email": "student4@university.edu"
            },
            {
                "username": "student5",
                "password": "student123",
                "studentId": "STU2024005",
                "department": "Artificial Intelligence",
                "email": "student5@university.edu"
            },
        ]

        for student in students:

            hashed_password = bcrypt.hashpw(
                student["password"].encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            await prisma.user.upsert(
                where={"username": student["username"]},
                data={
                    "create": {
                        **student,
                        "password": hashed_password,
                        "role": "student"
                    },
                    "update": {}
                }
            )

        print("Students seeded")

        # ==========================================
        # 3. SEED STAFF
        # ==========================================

        staff_members = [
            {
                "username": "itstaff",
                "password": "staff123",
                "email": "it@university.edu"
            },
            {
                "username": "librarian",
                "password": "staff123",
                "email": "library@university.edu"
            },
            {
                "username": "manager",
                "password": "staff123",
                "email": "manager@university.edu"
            }
        ]

        for staff in staff_members:

            hashed_password = bcrypt.hashpw(
                staff["password"].encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            await prisma.user.upsert(
                where={"username": staff["username"]},
                data={
                    "create": {
                        **staff,
                        "password": hashed_password,
                        "role": "staff"
                    },
                    "update": {}
                }
            )

        print("Staff seeded")

        # ==========================================
        # 4. SEED CATEGORIES
        # ==========================================

        categories = [
            {
                "name": "Academic",
                "description": "Courses, instructors, grades and attendance"
            },
            {
                "name": "Facilities",
                "description": "Buildings, classrooms and equipment"
            },
            {
                "name": "IT Services",
                "description": "Computers, internet, network and software"
            },
            {
                "name": "Library",
                "description": "Library resources and services"
            },
            {
                "name": "Transportation",
                "description": "University shuttle and parking"
            },
            {
                "name": "Administration",
                "description": "Registration, admissions and finance"
            },
            {
                "name": "Other",
                "description": "Other university-related issues"
            }
        ]

        for cat in categories:

            await prisma.category.upsert(
                where={"name": cat["name"]},
                data={
                    "create": cat,
                    "update": {}
                }
            )

        print("Categories seeded")

        # ==========================================
        # 5. SEED DEPARTMENTS
        # ==========================================

        departments = [
            {"name": "IT Services"},
            {"name": "Facilities Management"},
            {"name": "Library Services"},
            {"name": "Academic Affairs"},
            {"name": "Student Services"},
            {"name": "Finance Department"}
        ]

        for dept in departments:

            await prisma.department.upsert(
                where={"name": dept["name"]},
                data={
                    "create": dept,
                    "update": {}
                }
            )

        print("Departments seeded")

        # ==========================================
        # 6. FETCH STUDENTS
        # ==========================================

        student_records = {}

        for i in range(1, 6):

            username = f"student{i}"

            student_records[username] = await prisma.user.find_unique(
                where={"username": username}
            )

        # ==========================================
        # 7. FETCH DEPARTMENTS
        # ==========================================

        dept_records = {}

        for dept in departments:

            dept_records[dept["name"]] = await prisma.department.find_unique(
                where={"name": dept["name"]}
            )

        # ==========================================
        # 8. FETCH CATEGORIES
        # ==========================================

        category_records = {}

        for cat in categories:

            category_records[cat["name"]] = await prisma.category.find_unique(
                where={"name": cat["name"]}
            )

        # ==========================================
        # 9. SEED COMPLAINTS
        # ==========================================

        complaints = [

            # Academic complaints

            {
                "referenceNumber": "CMP-2026-001",
                "subject": "Incorrect Attendance",
                "description": "I attended the lecture but was marked absent in the attendance portal.",
                "department": "Academic Affairs",
                "category": "Academic",
                "student": "student1",
                "status": "Submitted",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-002",
                "subject": "Missing Assignment Marks",
                "description": "My assignment marks have not been uploaded despite submitting the assignment on time.",
                "department": "Academic Affairs",
                "category": "Academic",
                "student": "student2",
                "status": "In Progress",
                "priority": "medium"
            },

            {
                "referenceNumber": "CMP-2026-003",
                "subject": "Timetable Conflict",
                "description": "Two compulsory courses have been scheduled at the same time.",
                "department": "Academic Affairs",
                "category": "Academic",
                "student": "student3",
                "status": "Resolved",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-004",
                "subject": "Delayed Result Announcement",
                "description": "The result of the midterm examination has not been announced yet.",
                "department": "Academic Affairs",
                "category": "Academic",
                "student": "student4",
                "status": "Under Review",
                "priority": "low"
            },

            {
                "referenceNumber": "CMP-2026-005",
                "subject": "Course Registration Issue",
                "description": "I am unable to register for my required semester course.",
                "department": "Academic Affairs",
                "category": "Academic",
                "student": "student5",
                "status": "Pending",
                "priority": "high"
            },

            # IT complaints

            {
                "referenceNumber": "CMP-2026-006",
                "subject": "University WiFi Not Working",
                "description": "University WiFi frequently disconnects in the computer laboratory.",
                "department": "IT Services",
                "category": "IT Services",
                "student": "student1",
                "status": "In Progress",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-007",
                "subject": "Computer Lab Systems Not Working",
                "description": "Several computers in the laboratory are not starting properly.",
                "department": "IT Services",
                "category": "IT Services",
                "student": "student2",
                "status": "Submitted",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-008",
                "subject": "Student Portal Login Error",
                "description": "The student portal displays an error when trying to log in.",
                "department": "IT Services",
                "category": "IT Services",
                "student": "student3",
                "status": "Resolved",
                "priority": "medium"
            },

            {
                "referenceNumber": "CMP-2026-009",
                "subject": "Email Account Not Accessible",
                "description": "My university email account is not accepting my login credentials.",
                "department": "IT Services",
                "category": "IT Services",
                "student": "student4",
                "status": "Pending",
                "priority": "medium"
            },

            # Facilities complaints

            {
                "referenceNumber": "CMP-2026-010",
                "subject": "Broken Classroom Projector",
                "description": "The projector in classroom A-101 is not displaying anything.",
                "department": "Facilities Management",
                "category": "Facilities",
                "student": "student1",
                "status": "In Progress",
                "priority": "medium"
            },

            {
                "referenceNumber": "CMP-2026-011",
                "subject": "Classroom Air Conditioning",
                "description": "The air conditioning system in classroom B-204 is not working.",
                "department": "Facilities Management",
                "category": "Facilities",
                "student": "student2",
                "status": "Submitted",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-012",
                "subject": "Washroom Maintenance",
                "description": "The washroom facilities require maintenance and cleaning.",
                "department": "Facilities Management",
                "category": "Facilities",
                "student": "student3",
                "status": "Resolved",
                "priority": "medium"
            },

            # Library complaints

            {
                "referenceNumber": "CMP-2026-013",
                "subject": "Unavailable Course Books",
                "description": "Recommended books for the current semester are unavailable.",
                "department": "Library Services",
                "category": "Library",
                "student": "student4",
                "status": "Under Review",
                "priority": "medium"
            },

            {
                "referenceNumber": "CMP-2026-014",
                "subject": "Library Computer Issue",
                "description": "Library computers are running very slowly and frequently freeze.",
                "department": "Library Services",
                "category": "Library",
                "student": "student5",
                "status": "In Progress",
                "priority": "low"
            },

            # Transportation complaints

            {
                "referenceNumber": "CMP-2026-015",
                "subject": "University Shuttle Delay",
                "description": "The university shuttle regularly arrives late at the pickup point.",
                "department": "Student Services",
                "category": "Transportation",
                "student": "student1",
                "status": "Submitted",
                "priority": "medium"
            },

            {
                "referenceNumber": "CMP-2026-016",
                "subject": "Insufficient Shuttle Seats",
                "description": "There are not enough seats available for students during peak hours.",
                "department": "Student Services",
                "category": "Transportation",
                "student": "student2",
                "status": "Pending",
                "priority": "high"
            },

            # Administration complaints

            {
                "referenceNumber": "CMP-2026-017",
                "subject": "Fee Challan Issue",
                "description": "My fee challan contains an incorrect amount.",
                "department": "Finance Department",
                "category": "Administration",
                "student": "student3",
                "status": "Under Review",
                "priority": "high"
            },

            {
                "referenceNumber": "CMP-2026-018",
                "subject": "Student ID Card Delay",
                "description": "I have not received my student ID card after completing registration.",
                "department": "Student Services",
                "category": "Administration",
                "student": "student4",
                "status": "Resolved",
                "priority": "low"
            },

            # Other complaints

            {
                "referenceNumber": "CMP-2026-019",
                "subject": "Campus Cleanliness",
                "description": "Some common areas on campus require better cleaning and maintenance.",
                "department": "Facilities Management",
                "category": "Other",
                "student": "student5",
                "status": "Submitted",
                "priority": "low"
            },

            {
                "referenceNumber": "CMP-2026-020",
                "subject": "Lack of Drinking Water",
                "description": "The drinking water dispenser near the cafeteria is not functioning.",
                "department": "Facilities Management",
                "category": "Facilities",
                "student": "student3",
                "status": "Resolved",
                "priority": "high"
            }

        ]

        # Insert complaints

        for complaint in complaints:

            student = student_records[complaint["student"]]

            department = dept_records[complaint["department"]]

            category = category_records[complaint["category"]]

            if not student or not department or not category:
                raise ValueError(
                    f"Missing relation for {complaint['referenceNumber']}"
                )

            complaint_data = {
                "referenceNumber": complaint["referenceNumber"],
                "subject": complaint["subject"],
                "description": complaint["description"],
                "departmentId": department.id,
                "categoryId": category.id,
                "studentId": student.id,
                "status": complaint["status"],
                "priority": complaint["priority"]
            }

            await prisma.complaint.upsert(
                where={
                    "referenceNumber": complaint["referenceNumber"]
                },
                data={
                    "create": complaint_data,
                    "update": {}
                }
            )

        print("20 complaints seeded successfully!")

        # ==========================================
        # 10. FINAL SUMMARY
        # ==========================================

        total_users = await prisma.user.count()
        total_complaints = await prisma.complaint.count()
        total_categories = await prisma.category.count()
        total_departments = await prisma.department.count()

        print("\n========== SEED SUMMARY ==========")
        print(f"Total Users: {total_users}")
        print(f"Total Complaints: {total_complaints}")
        print(f"Total Categories: {total_categories}")
        print(f"Total Departments: {total_departments}")
        print("==================================")

    finally:
        await disconnect_db()


if __name__ == "__main__":
    asyncio.run(seed())

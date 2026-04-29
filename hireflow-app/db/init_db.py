#!/usr/bin/env python3
"""
HireFlow Pro — Database initializer and seed data loader
"""
import sqlite3
import os
import random
from datetime import datetime, date, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), 'hireflow.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn

def init_db():
    conn = get_db()
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    print("✓ Schema created")
    return conn

def seed_db():
    conn = get_db()
    cur = conn.cursor()

    # Check if already seeded
    cur.execute("SELECT COUNT(*) FROM clients")
    if cur.fetchone()[0] > 0:
        print("✓ Database already seeded")
        conn.close()
        return

    print("Seeding database...")

    # ─── Business Units ───────────────────────────────────
    bus_units = [
        ("Technology Services", "Engineering, DevOps, QA, Architecture"),
        ("Staffing Solutions",  "Talent Acquisition, Sourcing, Onboarding"),
        ("Business Operations", "Finance, Legal, Compliance, Facilities"),
        ("Sales & Marketing",   "Sales, Marketing, Client Success, BD"),
        ("Executive",           "C-Suite, Strategy, Board Relations"),
    ]
    cur.executemany("INSERT INTO business_units (name, description) VALUES (?,?)", bus_units)

    # ─── Departments ─────────────────────────────────────
    departments = [
        ("Engineering",    1, "Ravi Kumar",    4200000, "CC-001", "New York"),
        ("DevOps",         1, "Leo Chang",      980000, "CC-002", "San Francisco"),
        ("QA & Testing",   1, "Priya M.",       640000, "CC-003", "Austin"),
        ("Product",        1, "Leo Chang",      920000, "CC-004", "New York"),
        ("Sales",          4, "Sandra Bloom",  2800000, "CC-005", "New York"),
        ("Marketing",      4, "Jake Rivera",   1100000, "CC-006", "San Francisco"),
        ("HR & Talent",    2, "Aisha Kumar",    640000, "CC-007", "New York"),
        ("Sourcing",       2, "Carlos Mendez",  380000, "CC-008", "Austin"),
        ("Finance",        3, "Tom Wright",     580000, "CC-009", "New York"),
        ("Legal",          3, "Dana Howell",    420000, "CC-010", "New York"),
        ("Operations",     3, "Maya Patel",    1600000, "CC-011", "New York"),
        ("Design",         1, "Anna Forbes",    480000, "CC-012", "San Francisco"),
    ]
    cur.executemany(
        "INSERT INTO departments (name, business_unit_id, head_name, budget, cost_center, location) VALUES (?,?,?,?,?,?)",
        departments
    )

    # ─── Office Locations ─────────────────────────────────
    offices = [
        ("New York (HQ)", "New York", "USA", "Headquarters", 420),
        ("San Francisco", "San Francisco", "USA", "Regional", 310),
        ("Austin", "Austin", "USA", "Regional", 185),
        ("London", "London", "UK", "International", 140),
        ("Hyderabad", "Hyderabad", "India", "Development", 229),
    ]
    cur.executemany(
        "INSERT INTO office_locations (name, city, country, type, headcount) VALUES (?,?,?,?,?)",
        offices
    )

    # ─── Clients ──────────────────────────────────────────
    clients = [
        ("Acme Inc.",    "Technology",    "Staff Augmentation", "$145/hr",  "Net 30", "Brian Cole",    "brian@acme.com",    "550 Madison Ave, New York, NY", "Aisha Kumar",   98, "Active"),
        ("TechCorp",     "Finance",       "MSA + SOW",          "$165/hr",  "Net 30", "Sara Fine",     "sara@techcorp.com", "One Market St, SF, CA",         "Carlos Mendez", 94, "Active"),
        ("GloboCorp",    "Retail",        "Direct Hire",        "18% fee",  "Net 45", "Mike Rand",     "mike@globo.com",    "200 5th Ave, New York, NY",     "Jenny Liu",     42, "At Risk"),
        ("DataSys",      "Healthcare",    "MSA",                "$135/hr",  "Net 30", "Amy Ling",      "amy@datasys.com",   "300 Post St, SF, CA",           "Dev Rao",       86, "Active"),
        ("NovaTech",     "Manufacturing", "Staff Augmentation", "$120/hr",  "Net 30", "Rob Steel",     "rob@novatech.com",  "400 Industrial Blvd, Austin TX","Sara Hassan",   91, "Active"),
        ("HealthPlus",   "Healthcare",    "Direct Hire",        "20% fee",  "Net 45", "Lisa Grant",    "lisa@healthplus.com","100 Health Dr, Boston MA",    "Aisha Kumar",   77, "Active"),
        ("FinStar",      "Finance",       "Staff Augmentation", "$155/hr",  "Net 30", "Paul Monk",     "paul@finstar.com",  "Wall St, New York, NY",         "Carlos Mendez", 88, "Active"),
        ("RetailHub",    "Retail",        "MSA + SOW",          "$110/hr",  "Net 45", "Jen Watts",     "jen@retailhub.com", "Commerce Ave, Dallas TX",       "Jenny Liu",     65, "Active"),
    ]
    cur.executemany(
        "INSERT INTO clients (name, industry, contract_type, billing_rate, payment_terms, primary_contact, contact_email, address, account_manager, health_score, status) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        clients
    )

    # ─── Vendors ──────────────────────────────────────────
    vendors = [
        ("LinkedIn Talent Solutions", "Job Board",       "Sarah M.", "sarah@linkedin.com", "2026-12-31", 97, 28000, "Response rate ≥85%"),
        ("Sterling BGC",              "Background Check","John T.",  "john@sterling.com",  "2026-06-30", 99, 14000, "Turnaround within 72 hours"),
        ("TechStaff Inc.",            "Sub-Vendor",      "Mike R.",  "mike@techstaff.com", "2026-03-31", 82, 185000,"Submittal quality ≥90%"),
        ("Workday HCM",               "Technology",      "Lisa K.",  "lisa@workday.com",   "2027-01-31", 100, 18000, "99.9% uptime SLA"),
        ("Indeed",                    "Job Board",       "Amy L.",   "amy@indeed.com",     "2026-09-30", 94, 12000, "Cost-per-click ≤$2.50"),
        ("Checkr",                    "Background Check","Tom B.",   "tom@checkr.com",     "2026-08-31", 71,  8000, "Turnaround within 48 hours"),
        ("Greenhouse ATS",            "Technology",      "Jen S.",   "jen@greenhouse.io",  "2027-03-31", 96, 22000, "Data sync every 15 mins"),
        ("Rippling",                  "Technology",      "Dan P.",   "dan@rippling.com",   "2027-01-31", 98, 16000, "Payroll processed in <4hrs"),
    ]
    cur.executemany(
        "INSERT INTO vendors (name, category, primary_contact, contact_email, contract_end, sla_score, spend_mtd, sla_description) VALUES (?,?,?,?,?,?,?,?)",
        vendors
    )

    # ─── Employees ────────────────────────────────────────
    employees = [
        ("EMP-0001","Ravi",    "Kumar",    "ravi.kumar@hireflow.com",     "+1-212-555-0001","VP Engineering",      1, "Full-Time", "New York",     None, None, 220000, 0,   "2019-01-15","Active"),
        ("EMP-0002","Aisha",   "Kumar",    "aisha.kumar@hireflow.com",    "+1-212-555-0002","HR Director",         7, "Full-Time", "New York",     None, None, 180000, 0,   "2020-02-10","Active"),
        ("EMP-0003","Carlos",  "Mendez",   "carlos.mendez@hireflow.com",  "+1-512-555-0003","Sr. Recruiter",       8, "Full-Time", "Austin",       2,    None, 95000,  0,   "2021-03-22","Active"),
        ("EMP-0004","Jenny",   "Liu",      "jenny.liu@hireflow.com",      "+1-512-555-0004","Sr. Recruiter",       8, "Full-Time", "Austin",       2,    None, 92000,  0,   "2022-03-15","Active"),
        ("EMP-0005","Dev",     "Rao",      "dev.rao@hireflow.com",        "+1-415-555-0005","Recruiter",           8, "Full-Time", "San Francisco",2,    None, 80000,  0,   "2022-08-01","Active"),
        ("EMP-0006","Sara",    "Hassan",   "sara.hassan@hireflow.com",    "+1-415-555-0006","Recruiter",           8, "Full-Time", "San Francisco",2,    None, 78000,  0,   "2023-01-10","Active"),
        ("EMP-0007","Sandra",  "Bloom",    "sandra.bloom@hireflow.com",   "+1-212-555-0007","VP Sales",            5, "Full-Time", "New York",     None, None, 240000, 0,   "2018-06-01","Active"),
        ("EMP-0008","Marcus",  "Torres",   "marcus.torres@hireflow.com",  "+1-415-555-0008","Account Executive",   5, "Full-Time", "San Francisco",7,    1,    110000, 145, "2021-06-15","Active"),
        ("EMP-0009","Tom",     "Wright",   "tom.wright@hireflow.com",     "+1-212-555-0009","Finance Director",    9, "Full-Time", "New York",     None, None, 195000, 0,   "2019-09-01","Active"),
        ("EMP-0010","Maya",    "Patel",    "maya.patel@hireflow.com",     "+1-212-555-0010","Operations Manager",  11,"Full-Time", "New York",     None, None, 140000, 0,   "2020-04-01","Active"),
        ("EMP-0011","Leo",     "Chang",    "leo.chang@hireflow.com",      "+1-415-555-0011","VP Product",          4, "Full-Time", "San Francisco",None, None, 210000, 0,   "2020-07-01","Active"),
        ("EMP-0012","Anna",    "Forbes",   "anna.forbes@hireflow.com",    "+1-415-555-0012","Design Director",     12,"Full-Time", "San Francisco",None, None, 165000, 0,   "2021-01-15","Active"),
        ("CTR-0891","James",   "Obi",      "james.obi@contractor.com",    "+1-512-555-0891","DevOps Engineer",     2, "Contractor","Remote",       1,    5,    0,      120, "2026-04-21","Active"),
        ("EMP-1268","Lily",    "Nguyen",   "lily.nguyen@hireflow.com",    "+1-415-555-1268","UX Designer",         12,"Full-Time", "San Francisco",12,   None, 115000, 0,   "2026-04-14","Active"),
        ("EMP-1281","David",   "Kim",      "david.kim@hireflow.com",      "+1-212-555-1281","Sr. Software Engineer",1,"Full-Time", "New York",     1,    1,    160000, 0,   "2026-04-07","Active"),
        ("EMP-1284","Priya",   "Sharma",   "priya.sharma@hireflow.com",   "+1-512-555-1284","Sr. React Developer",  1,"Full-Time", "Remote",       1,    1,    155000, 0,   "2026-05-05","Onboarding"),
    ]
    cur.executemany(
        "INSERT INTO employees (emp_id,first_name,last_name,email,phone,job_title,department_id,employment_type,location,manager_id,client_id,salary,bill_rate,start_date,status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        employees
    )

    # ─── Timesheets ───────────────────────────────────────
    week_ending = "2026-04-25"
    timesheets = [
        (8,  1, "Acme Inc. / Dev Sprint",       week_ending, 40.0, 6.5,  145.0, "Pending"),
        (13, 5, "NovaTech / DevOps",             week_ending, 40.0, 4.0,  120.0, "Pending"),
        (15, 1, "Acme Inc. / Architecture",      week_ending, 40.0, 0.0,  145.0, "Pending"),
        (14, None, "Internal / Design",          week_ending, 38.5, 0.0,  0.0,   "Pending"),
        (16, 1, "Acme Inc. / Development",       week_ending, 40.0, 0.0,  145.0, "Pending"),
        (8,  1, "Acme Inc. / Sprint",            "2026-04-18", 40.0, 2.0,  145.0, "Approved"),
        (13, 5, "NovaTech / Deploy",             "2026-04-18", 40.0, 0.0,  120.0, "Approved"),
        (15, 1, "Acme Inc. / Review",            "2026-04-18", 38.0, 0.0,  145.0, "Approved"),
    ]
    cur.executemany(
        "INSERT INTO timesheets (employee_id,client_id,project,week_ending,regular_hours,overtime_hours,bill_rate,status) VALUES (?,?,?,?,?,?,?,?)",
        timesheets
    )

    # ─── Payroll Runs ─────────────────────────────────────
    payroll_runs = [
        ("2026-05-02", "2026-04-16", "2026-04-30", "Semi-Monthly FTE",   986,  1840000, 1380000, 460000, "Processing"),
        ("2026-05-05", "2026-04-21", "2026-05-04", "Contractor Bi-Weekly", 298, 320000,  272000,  48000, "Upcoming"),
        ("2026-05-15", "2026-05-01", "2026-05-15", "Semi-Monthly FTE",   986,  1840000, 0,        0,     "Scheduled"),
        ("2026-04-15", "2026-04-01", "2026-04-15", "Semi-Monthly FTE",   984,  1820000, 1365000, 455000, "Completed"),
    ]
    cur.executemany(
        "INSERT INTO payroll_runs (run_date,period_start,period_end,run_type,employee_count,gross_amount,net_amount,tax_amount,status) VALUES (?,?,?,?,?,?,?,?,?)",
        payroll_runs
    )

    # ─── Job Requisitions ─────────────────────────────────
    requisitions = [
        ("Sr. Software Engineer",   1, "Staff Augmentation",  1,  2, "High",   "Remote / New York",  140000, 160000, "2026-04-09", "Active"),
        ("Data Engineer",           4, "Staff Augmentation",  1,  3, "High",   "Remote",             130000, 150000, "2026-04-03", "Active"),
        ("Product Manager",         2, "Direct Hire",         4,  4, "Medium", "New York",           155000, 175000, "2026-04-15", "Active"),
        ("DevOps Architect",        1, "Staff Augmentation",  2,  5, "Medium", "Remote / SF",        145000, 165000, "2026-03-27", "Active"),
        ("UX Designer",             5, "Direct Hire",         12, 2, "Normal", "San Francisco",      100000, 120000, "2026-04-20", "Active"),
        ("Security Engineer",       3, "Staff Augmentation",  1,  6, "High",   "New York",           150000, 170000, "2026-04-12", "Active"),
        ("Data Scientist",          4, "Staff Augmentation",  1,  3, "High",   "Remote",             145000, 170000, "2026-04-01", "Active"),
        ("Scrum Master",            2, "Staff Augmentation",  1,  4, "Medium", "Austin",             110000, 130000, "2026-04-18", "Active"),
    ]
    cur.executemany(
        "INSERT INTO job_requisitions (title,client_id,engagement_type,department_id,recruiter_id,priority,location,comp_min,comp_max,opened_date,status) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        requisitions
    )

    # ─── Candidates ───────────────────────────────────────
    candidates = [
        ("Ananya",  "Reddy",     "ananya@email.com",  "+1-555-1001", "Hyderabad",      "Software Engineer",  5, "LinkedIn",   "linkedin.com/in/ananya",  "React,Node.js,TypeScript"),
        ("James",   "Park",      "jpark@email.com",   "+1-555-1002", "Remote",         "Data Engineer",      4, "Indeed",     "linkedin.com/in/jpark",   "Python,Spark,Kafka"),
        ("Fatima",  "Al-Hassan", "fatima@email.com",  "+1-555-1003", "Dubai",          "Product Manager",    7, "Referral",   "linkedin.com/in/fatima",  "B2B SaaS,Agile,Roadmap"),
        ("Kevin",   "Nguyen",    "kevin@email.com",   "+1-555-1004", "Austin",         "DevOps Architect",   8, "GitHub",     "linkedin.com/in/knguyen", "AWS,Kubernetes,Terraform"),
        ("Sam",     "Chen",      "sam@email.com",     "+1-555-1005", "San Francisco",  "DevOps Architect",   7, "LinkedIn",   "linkedin.com/in/schen",   "GCP,Docker,Jenkins"),
        ("Maria",   "Santos",    "maria@email.com",   "+1-555-1006", "Los Angeles",    "UX Designer",        5, "Career Site","linkedin.com/in/msantos", "Figma,Sketch,UX Research"),
        ("Alex",    "Kim",       "alex@email.com",    "+1-555-1007", "Seattle",        "Software Engineer",  6, "LinkedIn",   "linkedin.com/in/alexkim", "Java,Spring Boot,AWS"),
        ("Ryan",    "Okonkwo",   "ryan@email.com",    "+1-555-1008", "Atlanta",        "Software Engineer",  8, "Referral",   "linkedin.com/in/ryan",    "React,TypeScript,GraphQL"),
        ("Sofia",   "Patel",     "sofia@email.com",   "+1-555-1009", "Chicago",        "Product Manager",    9, "LinkedIn",   "linkedin.com/in/sofia",   "Enterprise SaaS,B2B,OKRs"),
        ("David",   "Kim",       "dkim@email.com",    "+1-555-1010", "New York",       "Software Engineer",  7, "Career Site","linkedin.com/in/dkim",    "React,Node.js,PostgreSQL"),
        ("Nina",    "Rodriguez", "nina@email.com",    "+1-555-1011", "Miami",          "Data Scientist",     5, "LinkedIn",   "linkedin.com/in/nina",    "Python,ML,TensorFlow"),
        ("Keisha",  "Brown",     "keisha@email.com",  "+1-555-1012", "New York",       "UX Designer",        6, "Referral",   "linkedin.com/in/keisha",  "Figma,Design Systems,Prototyping"),
        ("Amir",    "Chowdhury", "amir@email.com",    "+1-555-1013", "Dallas",         "Security Engineer",  8, "GitHub",     "linkedin.com/in/amir",    "CISSP,Pen Testing,SIEM"),
        ("Marcus",  "Lee",       "mlee@email.com",    "+1-555-1014", "Portland",       "DevOps Architect",   10,"LinkedIn",  "linkedin.com/in/mlee",    "AWS,Terraform,Kubernetes,Helm"),
    ]
    cur.executemany(
        "INSERT INTO candidates (first_name,last_name,email,phone,location,current_title,years_exp,source,linkedin_url,skills) VALUES (?,?,?,?,?,?,?,?,?,?)",
        candidates
    )

    # ─── Applications / Pipeline ──────────────────────────
    applications = [
        (1,  1, "Applied",    120000, 2),   # Ananya → Sr SWE
        (2,  2, "Applied",    135000, 3),   # James → Data Eng
        (3,  3, "Applied",    160000, 4),   # Fatima → PM
        (4,  4, "Applied",    150000, 5),   # Kevin → DevOps
        (5,  4, "Screening",  145000, 3),   # Sam → DevOps
        (6,  5, "Screening",  108000, 4),   # Maria → UX
        (7,  1, "Screening",  150000, 2),   # Alex → Sr SWE
        (8,  1, "Technical",  155000, 2),   # Ryan → Sr SWE
        (9,  3, "Technical",  165000, 4),   # Sofia → PM
        (10, 1, "Offer",      165000, 2),   # David → Placed (Sr SWE)
        (11, 7, "Applied",    140000, 3),   # Nina → Data Sci
        (12, 5, "Screening",  110000, 4),   # Keisha → UX
        (13, 6, "Screening",  155000, 6),   # Amir → Security
        (14, 4, "Technical",  165000, 5),   # Marcus → DevOps
    ]
    cur.executemany(
        "INSERT INTO applications (candidate_id,requisition_id,stage,expected_salary,recruiter_id) VALUES (?,?,?,?,?)",
        applications
    )

    # ─── Interviews ───────────────────────────────────────
    interviews = [
        (8, "Round 2 — Technical", "Video",    "Ravi Kumar, Priya M.",        "2026-05-01 10:00", "https://zoom.us/j/111", "Pending",   None),
        (9, "Panel Final",         "Video",    "Sandra B., Tom W., Leo C.",   "2026-05-02 14:00", "https://zoom.us/j/222", "Pending",   None),
        (13,"Round 1 — Technical", "Video",    "Sara Hassan",                 "2026-04-30 09:00", "https://zoom.us/j/333", "Overdue",   None),
        (12,"Portfolio Review",    "In-Person","Maya P., Jim A.",             "2026-04-28 15:00", "Room 4B",               "Submitted", "Advance"),
        (7, "Round 1 — Screen",    "Phone",    "Carlos Mendez",               "2026-04-29 11:00", "Phone",                 "Pending",   None),
        (14,"Round 2 — Technical", "Video",    "Dev Rao, Ravi K.",            "2026-05-03 11:00", "https://zoom.us/j/444", "Not Started",None),
    ]
    cur.executemany(
        "INSERT INTO interviews (application_id,round,format,interviewer,scheduled_at,location_link,scorecard_status,decision) VALUES (?,?,?,?,?,?,?,?)",
        interviews
    )

    # ─── Onboarding ───────────────────────────────────────
    onboardings = [
        (16, "Standard FTE",     "Marcus Torres",  "2026-05-05", 20,  "Pending",    "Pending", "Pending", "MacBook Pro 14", "In Progress"),
        (13, "Contractor",       "Dev Rao",        "2026-04-21", 65,  "In Progress","Pending", "Pending", "BYOD",           "In Progress"),
        (14, "Standard FTE",     "Anna Forbes",    "2026-04-14", 90,  "Complete",   "In Progress","Pending","MacBook Air M3","In Progress"),
        (15, "Standard FTE",     "Ravi Kumar",     "2026-04-07", 88,  "Complete",   "In Progress","Pending","MacBook Pro 14","In Progress"),
    ]
    cur.executemany(
        "INSERT INTO onboarding (employee_id,template,buddy_name,start_date,progress_pct,day30_status,day60_status,day90_status,equipment,status) VALUES (?,?,?,?,?,?,?,?,?,?)",
        onboardings
    )

    # ─── Onboarding Tasks ─────────────────────────────────
    tasks = [
        (1,"Offer letter sent",     "Documents",  1, "2026-04-25"),
        (1,"Offer letter signed",   "Documents",  0, "2026-05-01"),
        (1,"Background check",      "Compliance", 0, "2026-04-28"),
        (1,"I-9 verification",      "Compliance", 0, "2026-05-05"),
        (1,"Equipment provisioned", "IT",         0, "2026-05-01"),
        (1,"System access setup",   "IT",         0, "2026-05-05"),
        (1,"Benefits enrollment",   "HR",         0, "2026-05-10"),
        (1,"Day 1 orientation",     "HR",         0, "2026-05-05"),
        (2,"Offer letter sent",     "Documents",  1, "2026-04-15"),
        (2,"Offer letter signed",   "Documents",  1, "2026-04-16"),
        (2,"Background check",      "Compliance", 1, "2026-04-18"),
        (2,"I-9 verification",      "Compliance", 0, "2026-04-25"),
        (2,"Equipment provisioned", "IT",         1, "2026-04-20"),
        (2,"System access setup",   "IT",         1, "2026-04-21"),
        (2,"Benefits enrollment",   "HR",         0, "2026-04-30"),
        (2,"Day 1 orientation",     "HR",         1, "2026-04-21"),
    ]
    cur.executemany(
        "INSERT INTO onboarding_tasks (onboarding_id,task_name,category,is_complete,due_date) VALUES (?,?,?,?,?)",
        tasks
    )

    # ─── Invoices ─────────────────────────────────────────
    invoices = [
        ("INV-1098", 1, "Staff Augmentation", "2026-04-16","2026-04-30", 84500,  0, "2026-05-15", None, "Sent"),
        ("INV-1097", 2, "Staff Augmentation", "2026-04-16","2026-04-30", 62000,  0, "2026-05-15", "2026-04-27", "Paid"),
        ("INV-1096", 5, "Staff Augmentation", "2026-04-16","2026-04-30", 22400,  0, "2026-05-02", None, "Sent"),
        ("INV-1094", 1, "Staff Augmentation", "2026-04-01","2026-04-15", 82400,  0, "2026-04-30", "2026-04-28", "Paid"),
        ("INV-1092", 3, "Direct Hire",        None,        None,         38500,  0, "2026-04-25", None, "Overdue"),
        ("INV-1091", 4, "Staff Augmentation", "2026-04-01","2026-04-15", 51750,  0, "2026-04-30", "2026-04-26", "Paid"),
        ("INV-1089", 3, "Staff Augmentation", "2026-03-16","2026-03-31", 45200,  0, "2026-04-15", None, "Overdue"),
        ("INV-1087", 3, "Staff Augmentation", "2026-03-01","2026-03-15", 38800,  0, "2026-04-01", None, "Overdue"),
        ("INV-1086", 2, "Staff Augmentation", "2026-03-16","2026-03-31", 58500,  0, "2026-04-15", "2026-04-14", "Paid"),
        ("INV-1085", 1, "Staff Augmentation", "2026-03-16","2026-03-31", 79800,  0, "2026-04-15", "2026-04-13", "Paid"),
    ]
    cur.executemany(
        "INSERT INTO invoices (invoice_number,client_id,invoice_type,period_start,period_end,amount,tax_amount,due_date,paid_date,status) VALUES (?,?,?,?,?,?,?,?,?,?)",
        invoices
    )

    # ─── Activity Log ─────────────────────────────────────
    activity = [
        ("applications","1",  "stage_change",  "Priya Sharma — Offer accepted for Sr. React Dev at Acme Inc.", "Aisha Kumar"),
        ("invoices",    "1",  "sent",          "Invoice #INV-1098 sent to Acme Inc. — $84,500",                "System"),
        ("candidates",  "5",  "applied",       "5 new applications received for Data Engineer (DataSys)",      "System"),
        ("timesheets",  "1",  "approved",      "Timesheet approved for Marcus Torres — 46.5 hrs W/E Apr 25",   "Aisha Kumar"),
        ("invoices",    "7",  "overdue",       "Invoice #INV-1092 is now overdue — GloboCorp $38,800",         "System"),
        ("onboarding",  "2",  "started",       "James Obi onboarding started — DevOps Engineer at NovaTech",   "System"),
        ("invoices",    "2",  "paid",          "Payment received — TechCorp $62,000 via ACH",                  "System"),
        ("candidates",  "10", "hired",         "David Kim placed as Sr. Software Engineer at Acme Inc.",       "Dev Rao"),
    ]
    cur.executemany(
        "INSERT INTO activity_log (entity_type,entity_id,action,description,user_name) VALUES (?,?,?,?,?)",
        activity
    )

    conn.commit()
    conn.close()
    print("✓ Database seeded successfully")

if __name__ == "__main__":
    init_db()
    seed_db()
    print(f"✓ Database ready at: {DB_PATH}")

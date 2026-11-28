"""Portfolio profile, project case studies, experience, skills, and technical notes."""
NAME = 'Sameena Kausar'
EMAIL = 'sameenakausar070@gmail.com'
GITHUB = 'https://github.com/Sameena70'
LINKEDIN = 'https://www.linkedin.com/in/sameena70'
SITE = 'https://sameena70.github.io'
RESUME = '/resume/Sameena_Kausar_Resume.pdf'
RENEWGRID_WORKFLOW = [
 ('Request', 'A user submits an e-waste pickup request.'),
 ('Collect', 'A collector verifies the pickup and records proof.'),
 ('Recycle', 'A recycler records how the waste was processed.')
]
PROJECTS = [
 dict(slug='renewgrid', name='RenewGrid', category='Full-stack',
      description='A platform that helps people request e-waste pickup and helps collectors and recyclers track it through completion.',
      contribution='I built the web interface, API, and database as the sole developer during my Noorisys internship.',
      stack=['React','FastAPI','PostgreSQL','SQLAlchemy'], repo=GITHUB+'/RenewGrid',
      role='Sole developer', period='February–May 2026', visual='renewgrid',
      flow=['React interface','FastAPI routes','Services and repositories','PostgreSQL'], sections=[
 ('The problem','An e-waste pickup moves through several people. The person requesting it needs to know where it stands, while the collector, recycler, and administrator need to know who acts next. I built RenewGrid to give all four roles a shared record with a separate view for each role.'),
 ('How the system fits together','I built the dashboards and forms in React. FastAPI receives requests and passes business rules to a service layer. Repositories use SQLAlchemy to read and write PostgreSQL records, and Alembic manages changes to the database schema.'),
 ('Who can do what','Users submit requests, administrators assign pickups, collectors verify and record collection, and recyclers record processing. The API enforces access by role. I used JWT access and refresh tokens, bcrypt for password hashing, and rate limiting on login.'),
 ('How a pickup moves forward','When a collector accepts an assigned pickup, the service moves it to In Progress. The collector verifies the pickup with a QR code and uploads proof before marking it collected. After delivery, the recycler can record processing and completion. The application saves these changes in a pickup history.'),
 ('What happens after collection','Recyclers can update inventory and record payments. Background tasks create rewards and notifications after completion. Configurable rules drive price estimates and recycling recommendations. The reporting views include estimated environmental figures and PDF exports.'),
 ('Why I separated the workflow rules','Putting the transition rules in services lets the API and dashboards share the same decisions about which actions are allowed next. Linking each pickup to its waste submission and history gives each role a consistent record of what happened.'),
 ('What the source shows','The source shows the workflow rules, role checks, and stored records. It defines 13 pickup statuses, including a compatibility value. Verification for this case study is limited to source review and a browser simulation. A live deployment and production performance remain unverified.')]),
 dict(slug='typescript-suite', name='TypeScript Application Suite', category='Frontend & testing',
      description='Five browser applications, including a calculator, expense tracker, and typed API client.',
      contribution='I built the apps and wrote Vitest tests for calculations, input validation, and mocked requests.',
      stack=['TypeScript','Vitest','HTML','CSS'],repo=GITHUB+'/typescript-learning-projects',role='Independent project',period='2026',visual='typescript',flow=['Input','Typed logic','State','Render'],sections=[
 ('Context','The suite covers a scientific calculator, expense tracker, number guessing game, contact manager and typed REST API client. The projects demonstrate different kinds of application state and input handling in a browser.'),
 ('Application structure','The applications use native DOM APIs and modules, with separate logic, state, validation and UI concerns. TypeScript interfaces and strict typing make data contracts explicit. Browser storage supports persistence in applicable modules.'),
 ('Financial and contact workflows','The expense tracker contains financial calculations, SVG charts, recurring transactions and import/export functionality. The contact manager supports CRUD, search, filtering, groups, favorites and duplicate checks. These are useful examples of transforming structured records into an interface.'),
 ('API communication','The separate typed API client uses Fetch, asynchronous request handling and HTTP error handling. Its tests include mocked requests, so test cases do not need to depend on a live service.'),
 ('Testing and decisions','Pure calculation and validation functions can be tested independently from the DOM. The project source contains six test files and 118 explicit test declarations across the five projects. TypeScript compilation, ESLint and Prettier are configured.'),
 ('Verification and boundaries','Automated tests ran locally in the project repository; the portfolio does not reproduce the full Vitest runner. The calculator in the Dev Lab executes compiled logic from this project, while the remaining playgrounds are simplified browser demonstrations. The original applications are available as source repositories rather than hosted live demos.')]),
 dict(slug='book-reselling',name='Book Reselling System',category='Backend & data',
      description='A web application for listing used books, placing orders, and recording shipping details.',
      contribution='I built separate buyer, seller, and administrator workflows with Flask and MySQL.',
      stack=['Python','Flask','MySQL','HTML'],repo=GITHUB+'/Book-Reselling-System-python-mysql',role='Independent project',period='Prior project',visual='books',flow=['Buyer / seller','Flask routes','SQL queries','MySQL'],sections=[
 ('Context','A book resale application needs to connect listings to buyers, sellers, orders and shipping information. This project organizes those interactions through three role-specific interfaces.'),
 ('Implementation','Flask handles web routes and renders the application pages. MySQL stores relational records for users, books and orders. The application supports listing management, search, order placement and cancellation, shipping information and feedback.'),
 ('Data and access','The code uses Werkzeug password hashing, session-based authentication and parameterized SQL queries. Relational joins support the application views. These are implementation details, not a comprehensive security audit.'),
 ('Engineering decisions','A server-rendered application is a direct way to connect forms to database operations. Separating buyer, seller and administrator workflows makes the interface reflect different responsibilities.'),
 ('Verification and boundaries','The repository covers the described buyer, seller, and administrator workflows. Payment handling records payment details in MySQL rather than integrating a live payment gateway or production checkout.')]),
 dict(slug='smart-garbage',name='Smart Garbage Management',category='Backend & data',
      description='A web application for requesting waste pickups and tracking approvals, bins, and driver assignments.',
      contribution='I built the user, administrator, and driver dashboards and the status updates they share.',
      stack=['Python','Flask','MySQL','HTML / CSS'],repo=GITHUB+'/Smart-Garbage-Management-system-python-mysql-',role='Independent project',period='Prior project',visual='garbage',flow=['User request','Admin approval','Driver action','MySQL'],sections=[
 ('Context','Waste collection involves a request, a coordination step and a collection action. The application gives users, administrators and drivers separate views of the work.'),
 ('Implementation','Users can register, log in and submit pickup requests. Administrators manage bins and drivers, approve or reject requests and assign drivers. Drivers view full bins and mark bins as empty.'),
 ('Data and interface','Flask routes connect server-rendered forms and dashboards to MySQL. Database-backed status updates make the current state visible in the application.'),
 ('Engineering decisions','Role-specific pages provide a straightforward way to organize the collection process. Database records are the basis for the status displayed to different users.'),
 ('Verification and boundaries','This earlier foundational project uses session-based login with direct password comparison in database queries, so it should not be treated as production-grade authentication. Live GPS tracking and advanced reporting are outside its implemented scope.')])
]
EXPERIENCE = [
 ('Jun 2026 – Present','Software Engineer Intern','Noorisys Technologies Pvt. Ltd. · Malegaon, India','Contributed to assigned healthcare software features using Node.js and Supabase, event-driven checkup and follow-up reminders, and external API integration. Refined clinical logic and diagnosis ranking in Symptom Sorter, worked on speciality consultation forms, and tested ClinicDots and Qysmat functionality. Independently developed a Python data extraction solution. Commercial work is confidential; descriptions are limited to my assigned contributions.'),
 ('Feb – May 2026','Software Developer Intern','Noorisys Technologies Pvt. Ltd. · Malegaon, India','Independently developed RenewGrid using React, FastAPI and PostgreSQL, including role-based access, pickup state transitions, QR verification, dashboards and database-backed workflows.'),
 ('Aug – Nov 2024','Python Full Stack Intern','Sony · Maharashtra, India','Developed and tested Python-based web application features, backend logic and database operations during internship assignments.'),
 ('Jul – Aug 2024','Web Development Intern','InternPe · Remote','Built web application assignments using HTML, CSS and Express.js, including application routing and data handling.')
]
EXPERIENCE_HIGHLIGHTS = [
 'Contributed to healthcare software, automated checkup reminders and follow-ups, and tested clinical and subscription workflows.',
 'Built RenewGrid independently with React, FastAPI, and PostgreSQL.',
 'Developed and tested Python web application features and database operations.',
 'Built web application assignments with HTML, CSS, and Express.js.'
]
SKILLS = [('Programming','Python · TypeScript · JavaScript · SQL · Java · C'),('Frontend development','React · Vite · Tailwind CSS · HTML · CSS'),('Backend & databases','FastAPI · Flask · Node.js · Express.js · REST APIs · PostgreSQL · MySQL · Supabase · SQLAlchemy · Alembic'),('Automation & testing','Python automation · API integration · Vitest · Unit testing · Functional testing'),('Development tools','Git · GitHub · npm · Swagger/OpenAPI · VS Code')]
NOTES = [
 ('button-to-database','What happens between a button click and a database?','Frontend / API / data',[('Start with an intent','A pickup submission begins with form input. The interface can provide immediate validation and feedback, but the server must validate the request independently.'),('Cross the API boundary','An HTTP request carries structured data. A FastAPI router receives the request and dependencies can enforce authorization. A service evaluates business rules before requesting persistence.'),('Persist and respond','Repository operations use SQLAlchemy and PostgreSQL in RenewGrid. A response communicates the result; the client updates its interface or presents an error. This is a conceptual request path, not a captured network trace.')]),
 ('layers','Why separate routers, services and repositories?','Backend architecture',[('HTTP is not the business rule','A route receives a request and handles the HTTP-facing contract. A service is a place for application decisions, such as whether a pickup can advance.'),('Data access has its own concerns','A repository wraps database operations. Separating it from services can keep business decisions easier to inspect and reduce the need to repeat query logic.'),('A concrete example','RenewGrid organizes domains into routers, services and repositories. The separation is visible in the source. A layered design does not automatically guarantee test coverage, security or scalability.')]),
 ('state-transitions','Managing application workflows with state transitions','Business logic',[('A status is a contract','An application status describes where a record is in its lifecycle. Transitions should depend on the current state and permitted action, not only on the button a user clicks.'),('Guard the transitions','RenewGrid collector acceptance moves ASSIGNED to IN_PROGRESS. Collection requires proof-uploaded state, and delivery requires collected state. The browser lab illustrates a subset of these rules.'),('Keep a history','Status history makes it possible to see how a pickup progressed. A useful history includes the state, actor and time. The source includes a pickup_status_history model.')]),
 ('typed-testing','Why TypeScript and automated testing work together','Software quality',[('Types express expectations','Interfaces and typed functions help document data shapes during development. They do not replace runtime validation for user input or external API data.'),('Test the behavior','The calculator and expense tracker separate pure calculations from the interface. Unit tests can exercise ordinary cases and invalid input without rendering the entire application.'),('Read the evidence carefully','The TypeScript suite includes 118 explicit test declarations across six files. The Dev Lab runs a small independent set of checks against compiled calculator logic rather than executing the full Vitest suite.')])
]
NOTE_PREVIEWS = {
 'button-to-database': ('From a click to the database', ['Form', 'API', 'Database']),
 'layers': ('Routers, services, and repositories', ['Router', 'Service', 'Repository']),
 'state-transitions': ('How a pickup changes state', ['Assigned', 'In progress', 'Proof uploaded']),
 'typed-testing': ('Testing TypeScript logic', ['Arrange', 'Act', 'Assert'])
}

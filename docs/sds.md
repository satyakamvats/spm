# Software Design Specification

## Design

Flask blueprints separate authentication, event management, registration/notification and admin/export concerns. SQLite persists users, events, registrations and notifications through Python's built-in `sqlite3` module. Werkzeug provides password hashing. The browser calls HTML routes for the main workflow and `/api/events` for a small JSON API. Registration validation is performed before insertion and reinforced by the database unique constraint.

## UML diagrams

The following PlantUML sources can be rendered with PlantUML, VS Code PlantUML, or an online renderer.

### Use case

```plantuml
@startuml
left to right direction
actor Student
actor Organizer
actor Admin
rectangle "Department Event Registration System" {
  usecase "Sign up / Login" as U1
  usecase "Browse events" as U2
  usecase "Register / Unregister" as U3
  usecase "Create / Edit / Cancel event" as U4
  usecase "View attendees" as U5
  usecase "Export CSV" as U6
  usecase "Receive confirmation" as U7
}
Student --> U1
Student --> U2
Student --> U3
Student --> U7
Organizer --> U1
Organizer --> U4
Organizer --> U5
Organizer --> U6
Admin --> U4
Admin --> U5
Admin --> U6
@enduml
```

### Activity

```plantuml
@startuml
start
:Student selects event;
if (Logged in?) then (no)
  :Login;
endif
:Validate status, deadline, duplicate and seats;
if (Valid?) then (yes)
  :Insert registration;
  :Create notification;
  :Show confirmation;
else (no)
  :Show reason;
endif
stop
@enduml
```

### Sequence

```plantuml
@startuml
actor Student
participant Browser
participant Flask
database SQLite
Student -> Browser: click Register
Browser -> Flask: POST /events/{id}/register
Flask -> SQLite: read event and registration count
SQLite --> Flask: rules data
Flask -> SQLite: insert registration + notification
Flask --> Browser: confirmation redirect
Browser --> Student: success message
@enduml
```

### Class

```plantuml
@startuml
class User { id; name; email; password_hash; role }
class Event { id; title; venue; event_date; deadline; seat_limit; status }
class Registration { id; event_id; student_id; registered_at }
class Notification { id; user_id; message; created_at }
User "1" -- "many" Event : organizes
User "1" -- "many" Registration
Event "1" -- "many" Registration
User "1" -- "many" Notification
@enduml
```

### Deployment

```plantuml
@startuml
node "Student Browser" as browser
node "Jenkins CI/CD" as jenkins
node "Docker Hub" as registry
node "Local Minikube Kubernetes Cluster" as cluster {
  component "event-registration Deployment" as app
  component "Service" as service
  database "SQLite volume" as db
}
browser --> service
jenkins --> registry : push versioned image
registry --> app : pull image
app --> db
@enduml
```

# \# Department Event Registration System — User Stories

# 

# \## ABL 2 Product Backlog

# 

# This document contains the ten user stories prepared for the Department Event Registration System. The stories are organized under six epics and distributed across the two project sprints.

# 

# \## User Stories

# 

# | Epic | ID | User Story | Acceptance Criteria | Story Points | Sprint |

# |---|---|---|---|---:|---|

# | Authentication and Roles | ERS-1 | As a student, I can create an account and log in. | Valid account works; weak password and duplicate email are rejected. | 3 | Sprint 1 |

# | Authentication and Roles | ERS-2 | As a system, I protect role-specific actions. | Unauthenticated users are redirected and wrong roles are denied. | 3 | Sprint 1 |

# | Event Management | ERS-3 | As an organizer, I can create and edit events. | Required fields, positive seats and valid deadline are enforced. | 5 | Sprint 1 |

# | Event Management | ERS-4 | As an organizer, I can cancel an event. | Cancelled events remain visible and reject registration. | 3 | Sprint 1 |

# | Registration | ERS-5 | As a student, I can reserve an event seat. | Duplicate, full and late registrations are rejected. | 5 | Sprint 2 |

# | Registration | ERS-6 | As a student, I can unregister and receive feedback. | Registration is removed and success feedback is shown. | 3 | Sprint 2 |

# | Notifications | ERS-7 | As a student, I can view confirmation notifications. | Notifications show event and timestamp. | 3 | Sprint 2 |

# | Admin Dashboard | ERS-8 | As an organizer, I can inspect and export attendees. | Only owner/admin can access a CSV with attendee details. | 5 | Sprint 2 |

# | DevOps and Release | ERS-9 | As a team, I can verify each release. | Tests pass and health endpoint responds. | 5 | Sprint 2 |

# | DevOps and Release | ERS-10 | As a team, I can build and deploy a versioned release. | Jenkins builds, pushes and deploys a tagged image. | 5 | Sprint 2 |

# 

# \## Sprint Distribution

# 

# \### Sprint 1 — Core Application

# \- ERS-1: Signup and login

# \- ERS-2: Role authorization

# \- ERS-3: Create and edit events

# \- ERS-4: Browse and cancel events

# 

# \*\*Total: 14 Story Points\*\*

# 

# \### Sprint 2 — Integration and Deployment

# \- ERS-5: Register for an event

# \- ERS-6: Unregister and confirmation

# \- ERS-7: View confirmation notifications

# \- ERS-8: Attendee list and CSV export

# \- ERS-9: Automated tests and health check

# \- ERS-10: CI/CD deployment

# 

# \*\*Total: 26 Story Points\*\*

# 

# \## Project Backlog Summary

# 

# \- Epics: 6

# \- User Stories: 10

# \- Subtasks: 20

# \- Total Story Points: 40

# 

# \## Definition of Done

# 

# A user story is considered complete when:

# \- Its acceptance criteria are satisfied.

# \- Required implementation and validation are completed.

# \- Relevant tests pass.

# \- Changes are committed to GitHub.

# \- Related Jira work items are updated.

# \- Required documentation and evidence are maintained.

# 

# \## Traceability

# 

# The project backlog is maintained in Jira. The corresponding CSV source is `docs/jira-backlog.csv`. Implementation changes are maintained in the GitHub repository, with relevant commits and pull requests linked to the associated work items.


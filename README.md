# Campus Hostel & Roommate Finder

A progressive Django web application designed to streamline off-campus student accommodation hunting and hostel management[cite: 1].

## Project Proposal Overview
1. **What problem am I solving?**[cite: 1]
   University students struggle to find verified, vacant off-campus hostels within their budget without walking from building to building, while landlords lack a centralized platform to advertise vacant rooms.
2. **Who will use the application?**[cite: 1]
   - **Students:** Browsing verified hostels, comparing rent prices, and booking room viewings.
   - **Hostel Landlords / Caretakers:** Listing available rooms, updating vacancy statuses, and managing viewing requests.
3. **What will users be able to do with it?**[cite: 1]
   - Register and log in with role-based access (Student vs. Landlord).
   - *(Upcoming)* Landlords: Create, update, and delete hostel room listings (CRUD)[cite: 1].
   - *(Upcoming)* Students: Filter hostels by price/location, bookmark favorites in session, and submit viewing/booking forms[cite: 1].

## Current Milestone (Milestone 1: Setup, Authentication & Sessions)
- Initialized Django project structure and Git repository.
- Implemented custom user registration with role selection (`Student` / `Landlord`).
- Configured Django authentication (`login`, `logout`, `@login_required`) and session management (`request.session`).
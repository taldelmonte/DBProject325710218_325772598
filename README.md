# skyBound
SkyBound is a flight booking management system that is part of a broader travel package system.

Submitted by Tal Delmonte and Tamar Levenstein.

## Table of Contents
[Phase 1: Design and Build the Database](#phase-1-design-and-build-the-database)
-  [Introduction](#introduction)
-  [system characterization](#system-characterization)
-  [ERD (Entity-Relationship Diagram)](#erd-entity-relationship-diagram)
-  [DSD (Data Structure Diagram)](#dsd-data-structure-diagram)
-  [SQL Scripts](#sql-scripts)  
-  [Data](#data)
-  [Backup](#backup)
  
[Phase 2: Queries and constraints](#phase-2-Queries-and-constraints)
-  [Queries SELECT](#Queries-select)
-  [Queries UPDATE](#Queries-update)
-  [Queries DELETE](#Queries-delete)
-  [Rollback & Commit](#rollback--commit)
-  [Constraint](#constraint)
-  [Index](#index)

[Phase 3: Integration and Views](#phase-3-Integration-and-Views)
-  [ERD & DSD](#erd--dsd)
-  [Decisions made for integration](#decisions-made-for-integration)
-  [ERD Reverse Engineering Algorithm](#erd-reverse-engineering-algorithm)
-  [Integration Process and Command Breakdown](#integration-process-and-command-breakdown)
-  [Creation of Database Views](#creation-of-database-views)
-  [Execution of Queries on Views](#execution-of-queries-on-views)


[Phase 4: Programming](#phase-4-programming)
-  [Main customer and agents](#main-customer-and-agents)
-  [Main cursor and prices](#main-cursor-and-prices)
- [Database Triggers and Constraints Enforcement](#database-triggers-and-constraints-enforcement)

[Phase 5: Graphical User Interface (GUI)](#phase-5-graphical-user-interface-gui)
-   [Application Execution Instructions](#application-execution-instructions)
-   [Implementation Methodology and Development Tools](#implementation-methodology-and-development-tools)
-   [Application Screenshots and Functional Breakdown](#application-screenshots-and-functional-breakdown)


## Phase 1: Design and Build the Database
### Introduction
The Flight Booking Management System is designed to manage all aspects related to flight reservations in an organized and efficient manner.

This system focuses on handling core functionalities such as customer management, flight scheduling, bookings, payments, aircraft management, pilot assignments, destinations, and travel packages. It enables tracking and coordination of all data involved in the flight booking process while ensuring consistency and reliability.

By structuring the data in a relational database and applying appropriate constraints, the system ensures data integrity, prevents inconsistencies, and supports efficient data management.

#### This system is intended to support:

- Managing customers and their personal and contact details.
- Organizing and scheduling flights, including departure and arrival information.
- Managing bookings and linking them to customers and flights.
- Handling payments and tracking transaction details.
- Managing aircraft and their specifications.
- Assigning pilots to flights.
- Allowing customers to book flights as part of a travel package.
- Providing customers with a simple, clear, and user-friendly booking experience.
- Enabling administrators to track, monitor, and manage all system data and activities efficiently.

#### Potential Use Cases

- Customers can use the system to search for available flights, make bookings, and manage their reservations in a simple and convenient way.
- System administrators can manage all operational data, including customers, flights, bookings, payments, and aircraft details, ensuring the system runs efficiently.
- Pilots can be assigned to flights, and their status can be monitored and updated as needed.
- Managers can track all bookings and payments, monitor system activity, and ensure data accuracy and consistency across the system.
- This system improves the overall management of flight bookings by providing an organized, reliable, and user-friendly solution for all involved parties.

Overall, the system is designed to provide a structured and efficient solution for managing flight bookings, improving organization, data accuracy, and user experience for both customers and administrators.

### system characterization
These images represent the system administrator screens, which allow full management and control over all system data and operations.
#### Dashboard Screen 
Provides an overview of the system, including total bookings, customers, and general system statistics.
<img width="1757" height="795" alt="image" src="https://github.com/user-attachments/assets/506c3cf4-7d1e-4656-b0d9-350fde7b7647" />
#### Customer Management Screen
Allows viewing, adding, and updating customer details.
<img width="2052" height="494" alt="image" src="https://github.com/user-attachments/assets/edeb9b9e-89ee-4a3d-9847-8c439e9da049" />
#### Bookings Management Screen 
Provides access to all bookings, including updating status and linking to customers and flights.
<img width="1878" height="745" alt="image" src="https://github.com/user-attachments/assets/99e9e612-f6d1-411b-8b01-0575e7ccf31f" />
#### Flights Management Screen
Enables managing flights, including departure and arrival information.
<img width="1938" height="610" alt="image" src="https://github.com/user-attachments/assets/2251244d-d1d6-4838-85d7-a58f417325dd" />
#### Destination Management Screen
Allows managing destinations, including cities and countries.
<img width="1888" height="700" alt="image" src="https://github.com/user-attachments/assets/39daa7a2-6f0f-4660-be26-596933932c29" />
#### Travel Packages Screen
Enables creating and managing travel packages and their details.
<img width="1885" height="639" alt="image" src="https://github.com/user-attachments/assets/2a7c8c33-2357-411a-8d34-02474d5d3b29" />
#### Pilot Management Screen
Allows managing pilot information, including experience and status.
<img width="1859" height="578" alt="image" src="https://github.com/user-attachments/assets/4a10ad4e-2e6e-497f-93d9-ecf9637873ef" />
#### Aircraft Management Screen
Enables managing aircraft details such as model, type, and seat capacity.
<img width="1832" height="567" alt="image" src="https://github.com/user-attachments/assets/1f1829db-3c9a-4717-983d-a2e9e36e0411" />
#### Payment Management Screen 
Provides access to payment details and tracking of transactions.
<img width="1867" height="633" alt="image" src="https://github.com/user-attachments/assets/71c53f89-affc-40e2-b3f3-8308cb517da9" />
#### Customer Screen 
<img width="2079" height="920" alt="image" src="https://github.com/user-attachments/assets/d2c2903e-7c1b-496e-b921-76366549388a" />
<img width="1812" height="1149" alt="image" src="https://github.com/user-attachments/assets/80c9ee6b-664b-4a79-a708-557108925e63" />
Below is a link to the SkyBound system: https://skybound-travel-manager-149859389193.us-west1.run.app

###  ERD (Entity-Relationship Diagram)    
![ERD Diagram](Stage1/ERD_DSD_Diagrams/ERD.png)  
###  DSD (Data Structure Diagram)   
![DSD Diagram](Stage1/ERD_DSD_Diagrams/DSD1.png)

###  SQL Scripts  
Provide the following SQL scripts:  
- **Create Tables Script** - The SQL script for creating the database tables is available in the repository:  

📜 **[View `create_tables.sql`](Stage1/scripts/createTables.sql)**  

- **Insert Data Script** - The SQL script for insert data to the database tables is available in the repository:  

📜 **[View `insert_tables.sql`](Stage1/scripts/insertsTables.sql)**  
 
- **Drop Tables Script** - The SQL script for droping all tables is available in the repository:  

📜 **[View `drop_tables.sql`](Stage1/scripts/dropTables.sql)**  

- **Select All Data Script**  - The SQL script for selectAll tables is available in the repository:  

📜 **[View `selectAll_tables.sql`](Stage1/scripts/selectAll.sql)**

###  Data  
####  First tool: using [mockaro](https://www.mockaroo.com/) to create csv file
- #####  Entering a data to Customer table
     Group Number  scope 1-500
📜 [View `Customer_data.csv`](Stage1/mockarooFiles/Customer.csv)
- #####  Entering a data to TravelPack table
  Group Number  scope 1-500
📜[View `TravelPack_data.csv`](Stage1/mockarooFiles/TravelPack.csv)
- #####   Entering a data to Pilot table
    Group Number  scope 1-500
📜[View `pilot_data.csv`](Stage1/mockarooFiles/pilot.csv)

<img width="883" height="235" alt="image" src="https://github.com/user-attachments/assets/cbd1c392-c732-4f90-8ba9-e3b06d033333" />
<img width="791" height="322" alt="image" src="https://github.com/user-attachments/assets/c67dcdaa-56c5-441d-8645-daad46a2bba3" />

results for  the command `SELECT COUNT(*) FROM Apotropus;`:
<img width="136" height="88" alt="image" src="https://github.com/user-attachments/assets/f2fbc22d-2a00-4c01-b1a9-3c8dc9f07c97" />

####  Second tool: using external file to insert data
- #####  Entering a data to Aircraft and Destenition tables
    Groups Number  scope 1-20
📜[View `DataImportFiles.sql`](Stage1/DataImportFiles/insert.sql)

####  Third tool: using python to create csv file
#####  Script python: 📜[View `Script_python.py`](Stage1/Programing/insertScript.py)

- #####  Entering a data to Aircraft table
   Groups Number  scope 21-500
📜[View `AircrftOutput.csv`](Stage1/Programing/aircrft_output.csv)

- #####  Entering a data to Destenition table
  Groups Number  scope 21-500
📜[View `AircrftOutput.csv`](Stage1/Programing/aircrft_output.csv)

- #####  Entering a data to Booking table
  Groups Number  scope 1-20,000
📜[View `BookingOutput.csv`](Stage1/Programing/booking_output.csv)

- #####  Entering a data to Flight table
  Groups Number  scope 1-500
📜[View `FlightOutput.csv`](Stage1/Programing/flight_output.csv)

- #####  Entering a data to Payment table
  Groups Number  scope 1-20,000
📜[View `PaymentOutput.csv`](Stage1/Programing/payment_output.csv)

- #####  Entering a data to Operates table
  The Operates table defines the association between flights and pilots by linking Flight IDs with Pilot IDs.  
  The data was derived from existing system entities to ensure consistency and realistic relationships.
  The table contains 748 rows. 📜[View `OperatesOutput.csv`](Stage1/Programing/operates_output.csv)
  
- #####  Entering a data to Partof table
  The Partof table defines the association between Package ID and Destination ID.  
  The data was derived from existing system entities to ensure consistency and realistic relationships.  
  The table contains 1,536 rows.📜[View `PartofOutput.csv`](Stage1/Programing/partof_output.csv)

  ### Backup
  backups files are kept with the date of the backup:
  📜[View `BackupFolder`](Stage1/Backup)

  
  backups:
  
  <img width="891" height="719" alt="image" src="https://github.com/user-attachments/assets/17ab128c-6845-45a9-a32d-49e0ee3541bf" />

  <img width="740" height="353" alt="Screenshot 2026-04-07 145014" src="https://github.com/user-attachments/assets/da44ec2a-9989-46aa-aa67-d8ac3fcbfc41" />

  
restores:

<img width="2302" height="156" alt="image" src="https://github.com/user-attachments/assets/90cba5d3-c8a5-482e-9dce-9ae0866971d2" />



## Phase 2: Queries and constraints
### Queries SELECT
In this section, we present 8 complex SELECT queries that demonstrate advanced SQL usage, including aggregate functions, nested subqueries, JOIN operations, filtering, grouping, and ordering.
The queries are designed to extract meaningful insights from the database and reflect real-world use cases of the system.

The select queries are implemented in the file:📜 **[View `QueriesSELECT.sql`](Stage2/Queries.sql)** 

#### Query 1
This query retrieves customers who booked flights to London in the year 2027.
The result includes the customer’s first name, last name, and email address.
The query combines data from multiple tables: Customer, Booking, Flight, and Destination, and applies filters based on destination city and arrival year.

JOIN-Based Version: this version uses JOIN operations to connect all related tables in a single query.
It directly links customers to their bookings, flights, and destinations.

Subquery-Based Version:this version uses nested subqueries with IN conditions.Each step filters data gradually:first flights, then bookings, and finally customers.

Efficiency Comparison:in this specific case, the JOIN-based approach is more efficient because:
- It retrieves all related data in a single execution plan
- It allows the database optimizer to reduce redundant scans
- It performs better on large datasets due to index optimization

The subquery approach is easier to understand logically, but:
- It may cause repeated table scans
- It is generally less efficient for large-scale data retrieval
  
Conclusion:both approaches return the same result, but the JOIN-based solution is preferred in this case due to better performance and optimization in relational databases.

<img width="2014" height="1262" alt="image" src="https://github.com/user-attachments/assets/85daf98b-4b28-4981-9472-27a825c66d3c" />


#### Query 2
This query retrieves active pilots with more than 10 years of experience who have operated flights using Boeing aircraft.
The result includes the pilot’s full name and years of experience, ordered from highest to lowest experience.
The query combines data from the Pilot, Operates, Flight, and Aircraft tables.

JOIN-Based Version:this version uses JOIN operations to connect pilots to their flights and aircraft.
It directly filters pilots based on aircraft type and returns matching results.

EXISTS-Based Version:this version uses a subquery with EXISTS.
For each pilot, it checks whether there exists at least one flight they operated with a Boeing aircraft.

Efficiency Comparison:In this specific case, the EXISTS-based approach is often more efficient because:
- It only checks for the existence of a matching record
- It can stop searching as soon as a match is found
- It avoids creating large intermediate join results

The JOIN-based approach:
- Retrieves all matching combinations before filtering
- May process more data than necessary

Conclusion:both queries return the same result, but in this case the EXISTS-based solution is generally preferred, as it is more efficient when only checking for existence rather than retrieving full joined data.

<img width="2005" height="1261" alt="image" src="https://github.com/user-attachments/assets/b420bf06-e5ca-423b-85d4-ce0bec5184f4" />


#### Query 3
This query retrieves the top 5 travel packages that generated the highest revenue.
The revenue is calculated as the total sum of payments for bookings that are not cancelled.
The result includes the package name and total revenue, ordered from highest to lowest.
The query combines data from TravelPackage, Booking, and Payment tables.

JOIN-Based Version:this version uses JOIN operations to connect packages with bookings and payments.
It calculates the total revenue using SUM and groups the results by package.

Subquery-Based Version:this version uses a correlated subquery.
For each package, it calculates the total revenue by running a subquery that sums payments for that specific package.

Efficiency Comparison:in this specific case, the JOIN-based approach is more efficient because:
- The aggregation (SUM) is calculated once per group using GROUP BY
- It avoids repeated calculations
- It processes all data in a single execution plan

The subquery-based approach:
- Recalculates the SUM for each package separately
- Performs repeated scans on Booking and Payment tables
- Is less efficient, especially with large datasets
- 
Conclusion:both queries return the same result, but the JOIN-based solution is preferred in this case due to better performance and reduced redundant computations.

  <img width="2016" height="1269" alt="image" src="https://github.com/user-attachments/assets/c8d0f370-daa1-464f-b452-f8e1f0ad76db" />


#### Query 4
This query identifies flights with low occupancy, meaning flights with fewer than 20 confirmed passengers.
The result includes flight ID, origin city, destination city, total number of seats, and number of confirmed passengers.
The query combines data from Flight, Destination, Aircraft, and Booking tables.

JOIN-Based Version:this version uses JOIN operations to connect all related tables.
It calculates the number of confirmed passengers using COUNT and filters results using HAVING.

Subquery-Based Version:this version uses multiple correlated subqueries.
For each flight, it retrieves: origin and destination cities,seat count number of confirmed passengers
Each value is calculated separately using subqueries.

Efficiency Comparison:in this specific case, the JOIN-based approach is significantly more efficient because:
- All data is processed in a single grouped query
- The COUNT calculation is performed once per flight
- It avoids repeated access to the same tables

The subquery-based approach:
- Executes multiple subqueries for each flight
- Recalculates the passenger count multiple times
- Performs many repeated scans on the Booking table
  
Conclusion:both queries return the same result, but the JOIN-based solution is clearly preferred in this case due to much better performance and reduced redundancy.

<img width="2019" height="1266" alt="image" src="https://github.com/user-attachments/assets/e9796751-3ac2-4898-a43d-a43af080af67" />


#### Query 5
This query retrieves travel packages that offer the best value based on long duration and low price.
The result includes the package name, start and end dates, price, and calculated duration in days.
The query filters packages that:
- Last more than 7 days
- Cost less than 1500
The duration of each package is calculated by subtracting the start date from the end date.
Finally, the results are sorted by price in ascending order, and only the top 10 cheapest packages are returned.

<img width="1999" height="1259" alt="image" src="https://github.com/user-attachments/assets/c4a5e4b6-fec5-4b01-b83c-4498081004c7" />


#### Query 6
This query analyzes pilot workload by counting the number of flights assigned to each pilot during the month of November.
The result includes the pilot’s full name, license number, and the total number of assigned flights.
The query combines data from the Pilot, Operates, and Flight tables.
It filters flights based on the departure month (November), groups the results by pilot, and calculates the number of flights using the COUNT function.
Finally, the results are sorted in descending order to highlight the pilots with the highest workload.

<img width="2014" height="1231" alt="image" src="https://github.com/user-attachments/assets/e1f6efc0-2c30-498d-9ba5-b5733a3078c9" />


#### Query 7
This query identifies the top 5 countries whose customers generated the highest total revenue.
The result includes the country and the total amount of money spent by customers from that country.
The query combines data from the Customer, Booking, and Payment tables.
It considers only confirmed bookings, groups the data by country, and calculates the total revenue using the SUM function.
Finally, the results are sorted in descending order, and only the top 5 countries are returned.

<img width="2006" height="1214" alt="image" src="https://github.com/user-attachments/assets/7b51b4f3-cd2a-4d08-960b-1fa1500ad309" />


#### Query 8
This query acts as a smart flight search engine that retrieves available flights based on specific filters.
The result includes the origin city, destination city, departure date and time, and the calculated flight duration.
The query combines data from the Flight and Destination tables and filters flights that:
- Have a destination in France
- Depart between 06:00 and 12:00
- Are scheduled for the current date or later
The flight duration is calculated by subtracting the departure date and time from the arrival date and time.
Finally, the results are sorted by flight duration in ascending order, showing the shortest flights first.

<img width="2015" height="1232" alt="image" src="https://github.com/user-attachments/assets/4bd898a9-a047-405e-9e22-3c5d0de0ee38" />


### Queries UPDATE
In this section, we present 3 complex UPDATE queries that modify the database based on advanced conditions.
The queries demonstrate the use of subqueries, JOIN operations, date filtering, and logical conditions in order to update data in a meaningful and realistic way.
The update queries are implemented in the file:📜 **[View `QueriesUPDATE.sql`](Stage2/UPDATE.sql)** 


#### Query 1
This query updates the status of pilots who have not operated any flights in the last 6 months.
The query identifies pilots whose IDs do not appear in recent flight operations by using a subquery that joins the operates and flight tables.
Only flights with a departure date within the last 6 months are considered.
If a pilot has no such activity, their status is updated to 'Inactive'.

Before the update:

<img width="1985" height="1217" alt="Screenshot 2026-04-20 205818" src="https://github.com/user-attachments/assets/afc34268-ddf8-438f-844c-74fc5b97ca0c" />


running:

<img width="2016" height="1270" alt="Screenshot 2026-04-20 210008" src="https://github.com/user-attachments/assets/8ac416bd-af70-4d24-b620-419842e7d198" />


After the update:

<img width="1992" height="1221" alt="image" src="https://github.com/user-attachments/assets/c75e4f91-472e-499a-9502-5f0a573249c3" />


#### Query 2
This query increases the price of travel packages that are highly demanded.
It identifies packages that have more than 5 confirmed bookings by using a subquery with GROUP BY and HAVING.
For these packages, the price is increased by 20%.

Before the update:

<img width="2009" height="1265" alt="image" src="https://github.com/user-attachments/assets/07192ee0-46a8-4280-8586-c4c402d659bd" />


running:

<img width="2016" height="1252" alt="image" src="https://github.com/user-attachments/assets/46667549-e1a9-4433-bca8-6b975c600a50" />


After the update:

<img width="1880" height="1245" alt="image" src="https://github.com/user-attachments/assets/8ce9f05e-1a86-45e1-9939-c1f7d77f5290" />

#### Query 3
This query increases payment amounts by 10% for bookings associated with flights scheduled between September 1, 2026 and September 10, 2026.
The query first identifies relevant bookings using a JOIN between booking and flight tables, filtered by a specific date range.
It then updates the corresponding payment records using a subquery.

Before the update:

<img width="1994" height="1336" alt="image" src="https://github.com/user-attachments/assets/9fa8917b-b6e1-4012-a720-caf173d81746" />


running:

<img width="1988" height="1236" alt="image" src="https://github.com/user-attachments/assets/02618b21-275f-4cdb-84dc-a0ca60d51044" />


After the update:

<img width="1989" height="1231" alt="image" src="https://github.com/user-attachments/assets/531606ff-67db-4ac6-8fcd-a883bb9f4d59" />


### Queries DELETE
In this section, we present 3 complex DELETE queries that remove data from the database based on business rules and logical conditions.
The queries demonstrate the use of JOIN operations, subqueries, and temporal conditions to ensure safe and meaningful data deletion.
The delete queries are implemented in the file:📜 **[View `QueriesDELETE.sql`](Stage2/DELETE.sql)**


#### Query 1
This query deletes bookings that are associated with flights whose destination country is France.
The query uses a JOIN between the booking, flight, and destination tables to identify relevant records.
Only bookings linked to flights arriving in France are removed from the system.

Before the update:

<img width="1989" height="1222" alt="image" src="https://github.com/user-attachments/assets/727653f9-1018-4ba1-af47-fdf7daa982db" />


running:

<img width="2017" height="1266" alt="image" src="https://github.com/user-attachments/assets/fd2fb9a9-0fb2-41e6-871f-94f138cc3795" />


After the update:

<img width="2000" height="1234" alt="image" src="https://github.com/user-attachments/assets/369b689b-2dfe-4d57-ae57-1a84367db4ad" />


#### Query 2
This query deletes pilots who have not operated any flights in the last 8 months.
The query uses a subquery with a JOIN between the operates and flight tables to check pilot activity history.
If a pilot has not participated in any flight operations within the defined time period, their record is deleted.
This ensures that inactive pilots are removed from the system.

Before the update:

<img width="2010" height="1233" alt="Screenshot 2026-04-20 221611" src="https://github.com/user-attachments/assets/70819386-d25b-44ab-96bf-748332785633" />


running:

<img width="2000" height="1224" alt="image" src="https://github.com/user-attachments/assets/2ef99113-374e-40b7-bc0d-22ff25dfcf3b" />


After the update:

<img width="1998" height="1232" alt="image" src="https://github.com/user-attachments/assets/6de9ff95-3360-4a22-83b6-5fe12f0ae4ee" />



#### Query 3
This query deletes aircraft that have not been used in any flight during the last 3 years.
The query checks each aircraft against the FLIGHT table using a NOT EXISTS condition combined with a date filter.
If no flights are found for a given aircraft within the defined time period, the aircraft is removed from the database.
This reflects a real-world scenario where unused aircraft are removed from active records to optimize system efficiency and maintain data relevance.

Before the update:

<img width="2013" height="1232" alt="image" src="https://github.com/user-attachments/assets/b0550103-a05d-4d5d-a481-0d24d90b8a0b" />


running:

<img width="2016" height="1253" alt="image" src="https://github.com/user-attachments/assets/a29e2bd5-d3aa-4b97-8c4d-296f8ba64b40" />


After the update:

<img width="2013" height="1269" alt="image" src="https://github.com/user-attachments/assets/861dee71-b651-4a55-b551-d30fb2e148a4" />


### Rollback & Commit
The Rollback & Commit queries are implemented in the file:📜 **[View `QueriesRollback&Commit.sql`](Stage2/RollbackCommit.sql)**
BEGIN starts a transaction.
It marks the point where a group of SQL operations is treated as a single unit.
Without BEGIN, each SQL command is executed immediately and independently.
With BEGIN, changes are temporary until they are explicitly saved or cancelled.

COMMIT permanently saves all changes made during the transaction.
After COMMIT, the changes become final and cannot be undone.

ROLLBACK cancels all changes made during the transaction and restores the database to its previous state before BEGIN.

#### rollback:
This section demonstrates the use of the ROLLBACK command in SQL.
An UPDATE was executed on the AIRCRAFT table, increasing the number of seats for a specific aircraft (ID 4) from 260 to 270.
After verifying the change, a ROLLBACK command was executed, which reverted the database back to its original state.
The final result shows that the seat count returned to 260, proving that the changes were not permanently saved.

Before rollback & update:

<img width="986" height="1224" alt="image" src="https://github.com/user-attachments/assets/3f92d320-9946-4215-b0bc-eeff4371f712" />

running rollback:

<img width="978" height="1237" alt="image" src="https://github.com/user-attachments/assets/379d2a9e-ef79-48ec-8b2e-466af8e33272" />

After rollback:

<img width="983" height="1240" alt="image" src="https://github.com/user-attachments/assets/221193b3-37a2-40eb-a395-3fcc0ab9f609" />

#### commit:
This section demonstrates the use of the COMMIT command in SQL.
An UPDATE was executed on the PILOT table, increasing the experience years of a specific pilot.
After the update, the new value was verified (experience years = 13).
Then, a COMMIT command was executed to permanently save the changes in the database.

Before commit & update:

<img width="977" height="1269" alt="image" src="https://github.com/user-attachments/assets/1f4d2570-8ab8-4736-92a0-dbfb978dc15c" />

running commit:

<img width="988" height="1272" alt="image" src="https://github.com/user-attachments/assets/c8ea285b-bbfe-4ed0-9ae2-8b3a16cdfc3c" />

After commit:

<img width="972" height="1231" alt="image" src="https://github.com/user-attachments/assets/3f2e2761-16e5-45e2-9fe2-3e617b00a26f" />



### Constraint
The Constraint queries are implemented in the file:📜 **[View `QueriesConstraint.sql`](Stage2/Constraints.sql)**
#### Constraint 1
This constraint ensures that a flight cannot have the same origin and destination.
By enforcing that OriginDestinationID and FinalDestinationID must be different, the system prevents invalid flight routes where a flight starts and ends in the same location.
This improves data integrity and avoids logical errors in flight scheduling.

Introducing and running the constraint: 

<img width="2009" height="1282" alt="image" src="https://github.com/user-attachments/assets/048d60b7-2b38-48e3-9dac-f5bb69a90063" />

Attempt to enter data that violates the constraint:

<img width="1375" height="976" alt="image" src="https://github.com/user-attachments/assets/db3c7c09-36b6-4112-b239-c43f0f15299c" />


#### Constraint 2
This constraint ensures that every payment recorded in the system has a positive value.
By restricting the Amount field to values greater than zero, the system prevents invalid transactions such as zero or negative payments.
This guarantees financial data consistency and reflects real-world payment behavior.

Introducing and running the constraint: 

<img width="2017" height="1260" alt="image" src="https://github.com/user-attachments/assets/b4381db2-7c89-4ed1-9026-a2abee49330e" />

Attempt to enter data that violates the constraint:

<img width="1936" height="1228" alt="image" src="https://github.com/user-attachments/assets/d1f5a0c4-1089-49f1-a44c-1f9f93023b22" />


#### Constraint 3
This constraint ensures that a pilot's experience cannot be negative.
By enforcing ExperienceYears >= 0, the system prevents incorrect data entry that could result in unrealistic or invalid pilot records.
This maintains logical correctness and reliability of pilot information.

Introducing and running the constraint: 

<img width="1989" height="1256" alt="image" src="https://github.com/user-attachments/assets/8b0c0d09-65b6-464b-b881-0e56ea5049c2" />

Attempt to enter data that violates the constraint:

<img width="2005" height="1213" alt="image" src="https://github.com/user-attachments/assets/f826d2ed-3246-426b-91ff-e2270287ec8e" />


#### Index
The Index queries are implemented in the file:📜 **[View `QueriesIndex.sql`](Stage2/Index.sql)**
#### Index 1
This index was created on the City column in the DESTINATION table.
It improves performance for queries that filter destinations by city name.
Before adding the index, the query performed a full table scan (Seq Scan), which required checking all rows.
After adding the index, the database used an Index Scan, allowing it to quickly locate matching rows.
As a result, the execution time was reduced.

Before the index:

<img width="2016" height="1274" alt="image" src="https://github.com/user-attachments/assets/c1e64c69-c540-4eec-81a8-4ff1f45210bc" />

Creating the index:

<img width="2006" height="1281" alt="image" src="https://github.com/user-attachments/assets/b393520f-f243-4ca1-9fad-e499a3fcddec" />

After the index:

<img width="2013" height="1282" alt="image" src="https://github.com/user-attachments/assets/2bb62f38-f85c-4e1a-8294-ae42e5fde2b1" />

Results:
You can see that after adding the index, the database switched from using a serial scan (Seq Scan) to an index scan (Bitmap Index Scan). As a result, the system directly accessed the relevant rows without scanning 466 unnecessary rows, and the time decreased from 0.132ms to 0.096ms, which led to an improvement in execution time and a decrease in the load on the buffers.

#### Index 2
This index was created on the Status column in the BOOKING table.
It optimizes queries that filter bookings by their status (e.g., Confirmed).
Before the index, the query scanned the entire table.
After the index was added, the database used the index to directly access relevant rows.
This significantly improves performance, especially for large datasets.

Before the index:

<img width="2010" height="1260" alt="image" src="https://github.com/user-attachments/assets/1647b0a2-8b73-4373-a417-7356e10f79e6" />

Creating the index:

<img width="2005" height="1276" alt="image" src="https://github.com/user-attachments/assets/e00bb699-1fff-4bd3-af55-af2e07504b47" />

After the index:

<img width="2019" height="1248" alt="image" src="https://github.com/user-attachments/assets/22bf477e-dfea-4d17-b4f5-3706b017a9c8" />

Results:
You can see that after adding the index, the database switched from using a serial scan (Seq Scan) to an index scan (Bitmap Index Scan). As a result, the system directly accessed the relevant rows without scanning 9,435 unnecessary rows, and the execution time decreased significantly from 10.554ms to 0.986ms. This represents a major improvement in performance and a substantial reduction in the CPU and I/O resources required to filter the results

#### Index 3
This index was created on the DepartureDate column in the FLIGHT table.
It improves performance for queries that filter flights based on date ranges.
Before the index, the database performed a sequential scan.
After adding the index, it used an index-based search, reducing the number of rows scanned.
This results in faster query execution when filtering by date.

Before the index:

<img width="2000" height="1269" alt="image" src="https://github.com/user-attachments/assets/452afa83-fb63-4181-a450-be6721dd1543" />

Creating the index:

<img width="2011" height="1241" alt="image" src="https://github.com/user-attachments/assets/74d07395-ee43-490a-8a44-75a9dd2717d9" />

After the index:

<img width="2012" height="1266" alt="image" src="https://github.com/user-attachments/assets/1438c73a-9b05-4ae0-8f3e-a134fbe62346" />

Results:
You can see that after adding the index, the database switched from using a serial scan (Seq Scan) to an index scan (Bitmap Index Scan). As a result, the system directly accessed the relevant rows without scanning 30 unnecessary rows that didn't meet the date criteria. The execution time decreased from 0.546ms to 0.104ms, demonstrating that the index is highly effective for range-based queries, leading to better execution performance and a more efficient planning process.




## Phase 3: Integration and Views
### ERD & DSD
#### ERD we received-
<img width="2255" height="1085" alt="image" src="https://github.com/user-attachments/assets/be8e88c6-dbf2-427b-88c3-3a843e224a8d" />

#### DSD we received-
<img width="1918" height="1154" alt="image" src="https://github.com/user-attachments/assets/1577cbd4-72c8-4e66-8ec3-a122b66a483e" />

#### Integrated ERD-
<img width="2382" height="1121" alt="image" src="https://github.com/user-attachments/assets/5674b93c-2446-4e03-a473-e6f14a583604" />

#### Integrated DSD-
<img width="2329" height="1208" alt="image" src="https://github.com/user-attachments/assets/14495008-2875-4ef8-9d40-d77aedb6d2a8" />

### Decisions made for integration
The decisions we made were always to expand the database, meaning to add columns and not to remove them. 
Also, in the flight table, we removed the field called ORIGIN since we had such a relationship.

### ERD Reverse Engineering Algorithm
Database Reverse Engineering is the process of analyzing an existing physical database or logical schema (DSD) to reconstruct its high-level conceptual model (ERD). In this project, we systematically analyzed the integrated system's tables, columns, and constraints to rebuild the unified Entity-Relationship Diagram.
The ERD reverse engineering algorithm is implemented in the file:📜 **[View `ERD Reverse Engineering Algorithm`](Stage3/ERD%20Reverse%20Engineering%20Algorithm.pdf)**.

### Integration Process and Command Breakdown
The data integration process was executed directly on my database, DBSKY, which was chosen to serve as the unified and integrated database for the project. To import the data from the second database (NEWDB) smoothly and without errors, we followed a structured engineering pipeline for every entity:
- Key Shifting and Data Preparation (in NEWDB): As a preliminary step, we executed centralized UPDATE queries within the second system to modify the IDs representing Primary Keys (PK) and Foreign Keys (FK). This numerical shift (such as adding +500 or +20,000) was performed to guarantee that during data migration and merging, no duplicate key conflicts would arise against existing records in DBSKY.
- Structural Expansion and Table Alteration (in DBSKY): In the second phase, we added new columns to my tables in DBSKY that existed in the other team's system but were missing in ours. This allowed us to expand the entities and align them fully with the unified and integrated ERD.
- Data Migration via the dblink Component: In the final phase, we initialized and utilized the dblink extension within DBSKY to extract data directly from the remote NEWDB, factoring in the shifted keys and applying the appropriate business logic required for each specific table.

Before presenting the integration process for each individual table, it is important to clarify that the inclusion of the ON CONFLICT (primary_key) DO NOTHING clause at the end of the data migration queries serves one purpose only: to allow the script to be re-run without causing the system to crash.
Since a numerical shift (Offset) was performed in advance on the primary keys of the second system, it was fully guaranteed that all data would be successfully inserted during the first execution and no records would be lost. The DO NOTHING command only takes effect if there is a need to run the script again—whether for internal testing or to demonstrate the live data migration process to the professor during the project defense. In such a scenario, the database will identify that the records already exist from the previous run, quietly skip them, and complete the execution successfully without triggering any duplicate key constraint errors.

#### Agents Table
In our original system (DBSKY), there was no entity dedicated to managing travel agents, whereas the second system managed agents comprehensively and linked them directly to bookings. As part of the decision to adopt the unified ERD, it was decided to build this entity from scratch in our integrated system as a new independent parent table.

Since this table did not exist in our database at all, we recreated it in our local system and adopted its exact structure from the second database without adding or modifying any specific columns. At this stage, it is worth noting that there was no risk of record collisions or duplicates with our existing data, simply because this is a completely new table in the unified system. For this reason, the agent keys were migrated within their original numerical range without requiring a prior key-shifting process.

The data migration process itself was executed by utilizing the dblink component, which queried the agents list from NEWDB and inserted them directly into the newly created table in DBSKY. To guarantee a safe execution of the command and prevent errors in case of repeated script runs, an ON CONFLICT (agent_id) DO NOTHING clause was implemented into the query logic.

#### Customer Table
In our original system (DBSKY), the customer table already contained most of the core fields, including the customer ID, name, phone, email, country, and passport number. However, during the integration phase with the second system (NEWDB), we identified that we were missing the birth date field (birth_date), which was required and mandatory according to the unified and integrated ERD.

To adapt our local structure, we executed schema alteration commands (DDL) within DBSKY. As part of these commands, we added the new birth_date column and defined it as nullable at this stage so as not to block existing records in the table. In addition, we expanded our existing phone and passport number fields to VARCHAR(50) and completely dropped the original phone check constraint (chk_cust_phone). These changes were essential in order to prevent input length truncation errors and to allow a smooth import of phone numbers and passport formats coming from the merged system, which often included hyphens and varied formats.

Since our customer table was already populated with local data, there was a realistic risk of primary key collisions if an imported customer from NEWDB shared an identical identifier with an webpage customer in DBSKY. To neutralize this risk, a preliminary data preparation phase was performed on the source server (NEWDB), where we executed an UPDATE query that shifted all primary keys (customer_id) and their dependent foreign keys by a numerical offset of +500. This shift completely cleared the lower identifier range for our existing data and prevented any key duplication errors during the merger.

During the data migration phase, we utilized the dblink component to pull the shifted customer records from NEWDB. Throughout the INSERT command, we performed a full field alignment and injected a default value of 'Unknown' into the country field for the imported customers, since this specific data attribute was not maintained in their system. Finally, an ON CONFLICT (customerid) DO NOTHING clause was integrated at the end of the query to guarantee script stability and prevent crashes during repeated executions.

#### Booking Table
In our original system (DBSKY), the booking table was used to record basic data regarding the purchase of flights and travel packages by customers. In contrast, the second system (NEWDB) managed an expanded data section that tracked the actual number of travelers associated with each booking, and also linked each booking record directly to the travel agent who handled it.

To maintain the integrity of this shared information and align our database with the architecture of the unified ERD, we executed schema alteration commands (DDL) within DBSKY. As part of these commands, we expanded our local table and added two new columns: the passenger count field (travelers_count) and the handling agent identifier field (agent_id). Both fields were defined as nullable at this initial stage so as not to block existing bookings in our system, which did not contain this data originally.

Since the booking table in DBSKY was already populated with a large volume of records, there was a significant risk of primary key collisions against the imported booking records. To resolve this, the data preparation phase on the source server (NEWDB) included a massive numerical shift: we executed UPDATE queries there that pushed all booking primary keys (booking_id) by a numerical offset of +20,000. Concurrently, we also shifted the foreign keys for the customers and travel packages associated with these bookings by +500 to maintain referential integrity after the merger.

During the data migration phase, the dblink component was utilized to pull the shifted records from NEWDB and insert them into the expanded table in DBSKY. The fields were mapped precisely, and the shifted foreign keys were imported smoothly thanks to the prior structural changes. Finally, an ON CONFLICT (bookingid) DO NOTHING clause was integrated at the end of the query to guarantee stable and safe script execution without any duplicate key errors.

#### Travel Package Table
In our original system (DBSKY), the travel package entity managed general information about packages, such as the package name, trip type, duration, and their price. However, during the data architecture analysis of the second system (NEWDB), we found a different and more comprehensive business approach; their system linked each vacation package directly and consistently to the specific hotel where guests stay and to the pre-defined flight assigned to it.

To adopt the approach of the second system as determined in the shared ERD, we executed schema alteration commands (DDL) within DBSKY. As part of these commands, we expanded our local table and added two new foreign key columns: the hotel identifier field (hotel_id) and the flight identifier field (flight_id). These columns were defined as nullable at this initial stage so as not to damage or block existing travel packages already in our system, which did not originally contain these links.

Since the travel package table in DBSKY was already populated with data, there was a risk of primary key collisions against the imported packages. To resolve this bottleneck, the preliminary data preparation phase on the source server (NEWDB) included a structured numerical shift: we executed an UPDATE query there that shifted all package primary keys (package_id) by a numerical offset of $+500$. Concurrently, we also shifted the foreign keys of the flights associated with these packages by $+500$ to ensure they point to the correct, shifted flights after the merger in DBSKY.

During the data migration phase, we utilized the dblink component to pull the shifted package records from NEWDB and insert the new data into the expanded table in DBSKY. Throughout the retrieval, a precise mapping and alignment was performed. Finally, an ON CONFLICT (packageid) DO NOTHING clause was integrated at the end of the query to guarantee stable and safe script execution and prevent duplication errors during repeated runs.

#### Flight Table
In our original database, the flight table managed one-way departure and arrival details, aircraft identifiers, and routes, but did not include all the fields present in the second system. During the analysis of the second system, we identified that their data structure maintains additional columns for each flight, including the flight ticket price, the return date, and the airline. To support this model and enable full compatibility between the systems, we expanded our local table using schema alteration commands and added three new nullable columns so as not to affect our existing records in the system.

During the data preparation phase, to prevent primary key collisions against our existing flights, a structured numerical shift of +500 was performed on all flight identifiers within the source server. This shift ensured complete separation between the ranges and a smooth ingestion of all imported records.

During the data migration phase, we utilized the database link component to retrieve the shifted flight data from the second system and insert the new data into our expanded table. The query precisely mapped and aligned the fields, and a duplicate error prevention mechanism was integrated at the end to guarantee script immunity against crashes during subsequent runs.

#### Destination Table
In our original database, the destination table managed basic information about the geographical locations to which the company offers flights and vacation packages. During the data architecture analysis of the second system, we found a complete match in the existing data structure, and therefore we were not required to perform any structural changes or add new columns to our local table using schema alteration commands.

During the data preparation phase, to prevent primary key collisions against our existing destinations, a structured numerical shift of +500 was performed on all destination identifiers within the source server. This shift ensured complete separation between the ranges and a smooth ingestion of all imported records.

During the data migration phase, we utilized the database link component to retrieve the shifted destination data from the second system and insert the new data into our table. The query precisely mapped and aligned the fields, and a duplicate error prevention mechanism was integrated at the end to guarantee script immunity against crashes during subsequent runs.

#### payment Table
In our original system (DBSKY), the payment entity managed basic financial records of transactions. However, during the data architecture analysis of the second system (NEWDB), we found a more comprehensive business approach; their system included tracking the exact status of each financial movement in the system.

To adopt the approach of the second system as determined in the shared ERD, we executed schema alteration commands (DDL) within DBSKY. As part of these commands, we expanded our local table and added a new payment status column (payment_status). This column was defined as nullable at this initial stage so as not to damage or block existing payment records already in our system, which did not originally contain this data.

Since the payment table in DBSKY was already populated with data, there was a risk of primary key collisions against the imported payments. To resolve this bottleneck, the preliminary data preparation phase on the source server (NEWDB) included a structured numerical shift: we executed an UPDATE query there that shifted all payment primary keys (payment_id) by a numerical offset of +20,000. Concurrently, we also shifted the foreign keys of the bookings associated with these payments by +20,000 to ensure they point to the correct, shifted payment records after the merger in DBSKY.

During the data migration phase, we utilized the dblink component to pull the shifted payment records from NEWDB and insert the new data into the expanded table in DBSKY. Throughout the retrieval, a precise mapping and alignment was performed. Finally, an ON CONFLICT (paymentid) DO NOTHING clause was integrated at the end of the query to guarantee stable and safe script execution and prevent duplication errors during repeated runs.

#### Hotels Table
In our original database, the hotels entity did not exist initially, as our system focused on the independent management of flights and vacation packages without direct linking to accommodations. During the data architecture analysis of the second system, we identified an essential need to establish a complete infrastructure for the hotel sector to support the shared business model determined in the unified ERD, which dictates that each vacation package links directly to the specific hotel where guests stay.

To implement this new core entity, we executed schema creation commands within our database. As part of these commands, we created a completely new table that includes a dedicated primary key, columns for the hotel name, rating, and price per night, as well as a foreign key that links it directly and stably to our existing destination table, ensuring data integrity and the required logical relationship between the hotel and its geographical location.

During the data preparation phase, since this was a completely new table in our system, there was no risk of primary key collisions against existing records, but we needed to handle the foreign keys. Since the destination table of the second system underwent a prior numerical shift of +30 on the source server to prevent destination collisions, the destination identifiers within the imported hotels table were updated accordingly by +30, thereby ensuring that each hotel continues to point to its correct and appropriate destination after the merger is complete.

During the data migration phase, we utilized the database link component to pull the hotel records from the second system and insert the information into the new table we established. Throughout the retrieval, a precise mapping and alignment of the fields was performed, and a duplicate error prevention mechanism was integrated at the end of the query to guarantee stable and safe script execution and prevent issues during repeated runs of the integration file.

#### Pilot Table
During the merger and restructuring process, the pilot table remained exactly in its original state, and no structural changes or data migrations were required. The reason for this is that this entity, which manages the personal and employment details of the pilots employed by the company, existed solely in our original database and had no equivalent representation, trace, or parallel entity within the data architecture of the second system. Consequently, there was no need to add new columns, no updates or primary key shifts were executed on the source server, and the table was preserved in its entirety without any intervention.

#### Aircraft Table
The aircraft table, which manages the company's fleet of vehicles, remained exactly in its original state with no structural modifications or data streaming performed. Since the database of the second system did not hold a parallel entity for aircraft fleet management, but rather relied on existing assets or utilized a separate model that required no integration, extending its fields or adding new columns was unnecessary. Furthermore, because no new records were streamed into it from the second system, there was no risk of primary key collisions, allowing the table to maintain its original integrity.

#### Partof Table
In our original database, this relation table manages the connections between the various travel packages and the geographical destinations included within them. During the analysis of the second system, no parallel entities were found that would require the addition of fields, and therefore no structural changes were performed on this table.

During the data preparation and data migration phases, the table did not receive new records from the external system since the management information regarding package destinations relies entirely on our existing architecture. The keys of the original entities appearing in this table were kept at their original values, and the existing logical relationships between local packages and destinations remained stable and unchanged throughout the entire merger process.

#### operates Table
The operational authorization table serves as a relation table linking pilots to the specific flights they are certified to execute. During the system architecture analysis, we identified that the second system does not manage logistical data concerning pilots or flight authorizations, and therefore the original structure of the table was preserved in its entirety without requiring any schema alteration commands.

During the practical integration phase, no new data was streamed into this table since it represents internal operational connections exclusive to our company. The foreign key records pointing to existing flight and pilot identifiers maintained their original integrity, without any need to apply shift mechanisms or external migration queries.

### Creation of Database Views
The views are implemented in the file:📜 **[View `Views.sql`](Stage3/Views.sql)**.

#### Creating the view in our database-
This view consolidates data from three core legacy tables to present a centralized overview of customer travel package purchases. At the single-record level, the view displays critical transactional details for every purchase, including booking information (ID, date, and statuses like Pending or Confirmed), the purchasing customer's identity (ID and full name), and the specific package selected (ID, marketing name such as Asian Adventure, and total price). By utilizing the booking table as the central link connecting these entities, this view enables the marketing and sales departments to directly monitor which customer purchased which package and track its current fulfillment status, eliminating the need to write complex join queries for routine data retrieval.

<img width="1287" height="1037" alt="Screenshot 2026-05-28 180518" src="https://github.com/user-attachments/assets/0ecdf5f2-0bbf-4bca-9c5a-b529492129c4" />

#### Creating the view in the database we received-
This view consolidates data from five core transactional and operational tables of the acquired sector to provide a centralized overview of billing statuses, customer cash flow, and operational costs. At the single-record level, the view displays critical details for every captured payment, including financial transaction data (payment ID, exact amount, timestamp, and collection statuses), the linked booking ID, the assigned hotel alongside its nightly rate, and the operating airline. By establishing this direct link, the collection, accounting, and operations departments can perform targeted audits on the sector's revenue, identify financial failures in real time, analyze product profitability (hotel and flight costs versus payment amounts), and track exactly what resources were booked for each transaction without needing to execute complex cross-reference queries.

<img width="1290" height="1095" alt="image" src="https://github.com/user-attachments/assets/7c6b750e-79dc-4e30-bab0-735a53cb550d" />

### Execution of Queries on Views
The Queries on Views are implemented in the file:📜 **[View `QueriesViews.sql`](Stage3/QueriesViews.sql)**.

#### Creating the Queries in our database-
##### Query 1 
This query filters and evaluates high-value confirmed transactions from the created view. It retrieves the booking ID, the customer's full name, the package name, and its price for all records where the booking status is finalized (Confirmed) and the package price exceeds 1500 units. The results are sorted in descending order by price, providing management and client relations teams with immediate visibility into the top-tier premium transactions for further operational tracking and dedicated service.

<img width="1476" height="837" alt="image" src="https://github.com/user-attachments/assets/2d31e6d3-4480-4d75-b115-33d42df3e3f6" />


##### Query 2 
This query generates an analytical summary report to assess the overall sales performance of each travel package within the original sector. By grouping the view's data by the package name (GROUP BY), the query applies aggregate functions to calculate the total number of orders placed for each package (COUNT) and the cumulative revenue generated (SUM of the package price). The output is sorted in descending order by total revenue, allowing operations and marketing managers to instantly identify the most profitable and popular packages across the organization.

<img width="1517" height="489" alt="image" src="https://github.com/user-attachments/assets/ac641777-9269-4c5e-a372-04c2daeb0fd2" />

#### Creating the Queries in the database we received-
##### Query 1 
This query targets and isolates high-value failed financial transactions within the acquired sector's view. It retrieves the payment ID, exact transaction amount, linked booking ID, and the customer's full name for all records where the payment status is explicitly marked as 'Failed' and the transaction value exceeds 1500 units. The output is sorted in descending order by the amount, providing the collections department with an immediate action list to resolve high-priority billing and clearance issues.

<img width="1464" height="845" alt="image" src="https://github.com/user-attachments/assets/61fc4049-677d-4c49-8f9f-95a681e30a57" />

##### Query 2 
This query generates a multi-dimensional financial performance report that analyzes revenue distribution across both operating airlines and transaction states simultaneously. By grouping the consolidated data by two distinct dimensions—operating airline and payment status—the query applies aggregate functions to determine the exact volume of bookings (COUNT) and the cumulative revenue generated (SUM) for every specific combination. The resulting output is ordered by total revenue in descending order, providing management with a granular, strategic view of which airline partnerships drive the highest successfully realized cash flow, while instantly highlighting exposure to outstanding balances or failed transactions across different carriers.

<img width="1130" height="641" alt="image" src="https://github.com/user-attachments/assets/0f1b2eeb-34a3-4335-bda0-b411a0554e40" />

## Phase 4: Programming
### Main customer and agents
The main 1 implemented in the file:📜 **[View `main-customer and agents.sql`](Stage4/main_customer_and_agents.sql)**.

This program is structured as an anonymous block (DO $$) designed to execute an integrated business workflow. It combines data retrieval and financial calculations for customers with automated back-office operations, specifically the automatic assignment of travel agents to unassigned bookings.
The program demonstrates a comprehensive integration of advanced PL/pgSQL programming constructs:
- Array Interation (FOREACH): Dynamically loops through a collection of customer IDs, testing both valid and invalid records.
- Exception Handling Mechanism (EXCEPTION): Utilizes localized inner blocks to isolate execution steps, preventing the entire program from crashing when encountering invalid inputs.
- Conditional Branching (IF/ELSE): Evaluates business criteria to direct application logic and format descriptive outputs.
- Data Manipulation Language (DML): Actively modifies database state and monitors table records before and after invoking the core business logic.

Participating Components and Operational Logic:

#### The Function public.fn_customer_booking_summary
The function accepts a customer ID (p_customer_id) and returns a table structure (RETURNS TABLE) containing a single aggregated row: the customer's full name, their total number of bookings, the count of confirmed bookings, the count of cancelled bookings, the number of failed payments, and the total monetary sum of successfully completed payments.
what is do:

- It first performs a validation check against the customer table to verify if the ID exists. If the customer is missing, it triggers a custom error using RAISE EXCEPTION.
- It declares and opens an Explicit Cursor, performing an inner join between the booking and payment tables filtered by the specific customer ID.
- It iterates through the dataset via a standard LOOP construct into a RECORD variable, incrementing counters conditionally (e.g., separating 'Confirmed' vs 'Cancelled' booking statuses).
- Upon completion, it writes a trace log into public.program_log and returns the aggregated record using RETURN QUERY.
- 
The The Function public.fn_customer_booking_summary implemented in the file:📜 **[View `fn_customer_booking_summary.sql`](Stage4/Function__CustomerBookingSummary.sql)**.


#### The Stored Procedure public.pr_assign_agents_to_unassigned_bookings
This procedure is engineered to perform a bulk operational update on the database. It scans the system for bookings created without an assigned agent (agent_id IS NULL) and automatically assigns an active travel agent. It accepts a limitation parameter (p_limit) to restrict the number of rows modified in a single execution.

what is do:
- It targets and retrieves the first available agent ID from the agents table.
- It initializes a FOR loop over the unassigned booking records, enforcing the maximum row limit provided by the input argument.
- For each targeted row, it executes an active UPDATE (DML) statement, setting the agent_id to the selected agent.
- Finally, it records the total number of successfully updated rows into the system logs table (program_log).

<img width="2175" height="1168" alt="image" src="https://github.com/user-attachments/assets/09beca8a-bf3e-40d6-8285-e366362958b7" />

The program execution output in the Messages tab definitively demonstrates the accuracy of the core business logic and the successful integration between the various system components. In the first phase of the execution, the function fn_customer_booking_summary accurately retrieved and processed live database records for Customer 1 (35 bookings, 144,884.99 NIS) and Customer 2 (34 bookings, 167,459.22 NIS), validating the proper operation of the explicit cursor and internal loops. Furthermore, the implementation of the EXCEPTION handling block proved the program's robustness; the error triggered by the non-existent Customer ID -999 was gracefully caught and logged without causing the entire script to crash. In the second phase, a clear database modification (DML) was verified through the stored procedure pr_assign_agents_to_unassigned_bookings. The system metrics confirm that the volume of unassigned bookings without an agent decreased in real-time from 17,395 to 17,390. This precise adherence to the 5-row restriction defined by the Limit parameter provides concrete evidence of successful transaction management and data manipulation, fully satisfying all stage requirements.

### Main cursor and prices
The main 2 implemented in the file:📜 **[View `main-cursor and prices.sql`](Stage4/main_cursor_and_prices.sql)**.

This program is structured as an anonymous block (DO $$) designed to execute an advanced business workflow. It integrates the retrieval of top-tier (VIP) transactional data with conditional, bulk price adjustments for travel packages based on real-time hotel performance metrics.
The program demonstrates a seamless integration of complex PL/pgSQL programming elements:
- Dynamic Cursor Management (REFCURSOR): Receives an open cursor reference from an external function and independently manages data retrieval within the main block.
- Manual Fetch Iteration (LOOP and FETCH): Maintains full operational control over row-by-row data streaming from the cursor, applying customized exit criteria.
- Dynamic Target Row Identification: Employs table joins and row limitations (LIMIT) to systematically isolate specific target records that trigger the core business logic.
- Conditional Bulk Modifications (Bulk DML): Invokes a stored procedure that adjusts product pricing based on data intersected from related tables, followed by a conditional evaluation to verify the modification.

Participating Components and Operational Logic:

#### The Function public.fn_high_value_bookings_cursor
What it displays and returns: This function is designed to identify the highest-value VIP bookings in the system. It accepts a minimum price threshold parameter (p_min_amount) and returns a reference pointer to a dynamic cursor (REFCURSOR) containing the qualifying booking records, sorted from highest to lowest value.

what is do:
- The function initializes an internal transaction context and defines a REFCURSOR variable.
- It actively opens a query mapping (OPEN ... FOR) that joins the booking, customer, and travel package tables, filtering the dataset by the provided minimum threshold argument.
- Instead of consuming the data internally, it keeps the cursor open and returns the cursor reference string back to the calling main program, drastically reducing server memory overhead.

The The Function  public.fn_high_value_bookings_cursor implemented in the file:📜 **[View `fn_high_value_bookings_cursor.sql`](Stage4/Function__HighvalueBookingCursor.sql)**.

#### The Stored Procedure public.pr_update_package_prices_by_hotel_rating
What it displays and returns: This procedure executes a bulk, controlled pricing adjustment within the travel packages table (travelpackage) based on the latest performance ratings found in the associated hotels table. It takes an increase percentage for premium hotels, a discount percentage for lower-rated hotels, and an execution row limit as parameters.

what is do:
- It initializes a FOR loop over the package records, establishing an inner join with the hotels table to evaluate the live rating column.
- Utilizing an IF condition, it identifies top-performing hotels (ratings above 4.5) and updates their package prices upward by the specified increase percentage.
- Similarly, for lower-performing hotels (ratings below 3.0), it applies the discount percentage downward to make those packages more commercially competitive.
- The procedure strictly enforces the maximum updated row cap per execution based on the provided Limit parameter.

<img width="1502" height="967" alt="image" src="https://github.com/user-attachments/assets/5986500a-8dea-4847-b8aa-0f950643ab71" />

he second program execution output in the Messages tab, as displayed in image_97330b.png, definitively demonstrates the accuracy of the complex core business logic and the successful integration between the various advanced system components. In the first phase of the execution, the function fn_high_value_bookings_cursor successfully opened and passed a REFCURSOR variable, from which the main block manually fetched the top 3 high-value VIP transactions (valued at exactly 17,229.89 NIS each) for customers Tucky Lebbon, Yancey Muggleston, and Bartholomeus Rewcastle, validating the proper operation of dynamic cursor streaming. In the second phase, a clear database modification (DML) and dynamic capability were verified through the stored procedure pr_update_package_prices_by_hotel_rating. The system automatically isolated Package ID 501 (Vegetable Potstickers), which is linked to a hotel with a low rating of 1.0, and successfully applied the targeted 10% discount clause. As documented in the SUCCESS log trace, the package price was updated in real-time from 42.52 NIS to 38.27 NIS, providing concrete evidence of flawless conditional bulk data manipulation and transaction management, fully satisfying all stage requirements.

### Database Triggers and Constraints Enforcement

This section details the automated business rules and data integrity constraints enforced at the database level using PL/pgSQL database triggers. These triggers serve as systemic "gatekeepers" that dynamically intercept data manipulation events (`BEFORE INSERT` / `BEFORE UPDATE`) to validate logic and protect the database from illegal states.

---

#### Trigger 1: Package Price Modification Guard
The trigger `trg_validate_package_price_update` is implemented in the file: 📜 **[View `trg_validate_package_price_update.sql`](Stage4/Triger_package_price_update)**.

This row-level trigger is explicitly bound as a `BEFORE UPDATE OF price` on the `public.travelpackage` table. It ensures that pricing adjustments strictly adhere to commercial limitations and technical standards before changes are permanently committed to disk.

**What it does:**
- **Technical Integrity Check:** Validates that incoming values are neither `NULL` nor non-positive (zero or negative). If an illegal value like `-100` is submitted, it halts execution immediately using `RAISE EXCEPTION`.
- **Dynamic Variance Computation:** Evaluates the relative percentage difference between the historical cost (`OLD.price`) and the proposed cost (`NEW.price`).
- **Customer Protection Rule:** Queries the `public.booking` table to scan for active sales (`status = 'Confirmed'`). If a verified purchase exists for that package, the trigger restricts pricing modifications from exceeding a **30% variance threshold** to ensure system stability and fair client billing.
- **Automated Audit Logging:** Upon passing all verification checks, it logs a comprehensive telemetry trace (old price, new price, percentage change, and active booking metrics) straight into `public.program_log`.

> **Verification Scenario Test:** Applying a standard 5% price increase successfully completes and generates a clean audit record in the telemetry table. Attempting to update a package price to `-100` triggers Stage 1 of the validation loop, throwing an explicit system error and forcing an immediate database **Rollback**.

---

#### Trigger 2: Booking Travelers Count Sanitizer
The trigger `trg_validate_travelers_count` is implemented in the file: 📜 **[View `trg_validate_travelers_count.sql`](Stage4/Triger_validate_travelers_count)**.

This row-level sanitizer runs as a `BEFORE INSERT OR UPDATE OF travelers_count` on the `public.booking` table. It guarantees that any document entering the transaction stream holds a logically sound quantity of participating passengers.

**What it does:**
- **Automated Data Correction:** Intercepts missing configurations where the user forgot to specify the group size (`NEW.travelers_count IS NULL`) and overrides the parameter to a logical system default of `1` instead of throwing a disruptive crash error.
- **Physical Boundary Enforcement:** Acts as an unyielding boundary condition by explicitly checking for zero or negative values (`NEW.travelers_count <= 0`). Because an itinerary cannot accommodate a zero or negative headcount, the trigger drops the execution immediately with a custom `RAISE EXCEPTION`.

> **Verification Scenario Test:** Emitting an update statement assigning `NULL` to the traveler count of a booking results in an automatic runtime conversion to `1` by the trigger, which can be immediately proven with a subsequent `SELECT` query. Conversely, injecting a value of `-3` trips the second conditional guard clause, raising a red execution alert and completely blocking the entry from mutating database states.

## Phase 5: Graphical User Interface (GUI)
### Application Execution Instructions
#### Introduction and System Purpose
The **SkyBound Aviation & Travel Management System** is an advanced enterprise logistics platform that integrates and synchronizes flights, hotel accommodations, travel agents, and complex vacation packages. Built upon a stable Client-Server architecture, this responsive desktop application serves as a secure graphical frontend interacting directly with the transactional **PostgreSQL** relational database developed in the earlier phases of this project. 

The system provides a unified interface split into two primary paradigms: a personalized client-facing web portal and a comprehensive administration command center. This ensures data integrity, minimizes operational complexity, and facilitates robust real-time auditing.

#### Critical Prerequisites
Before executing the application, choose one of the following deployment paths depending on your local environment:

#### Option A: Traditional Local Execution
1. **Active Database Instance:** A local or remote PostgreSQL server (v15+) must be running, housing all database schemas, relational tables, functions, triggers, and procedures compiled in prior phases.
2. **Credential Synchronization:** Open the configuration script 📜 **[View `database.py`](DBProject325710218_325772598/Stage5/CodeSystem/database.py)** and manually adapt the macro parameters (`DB_NAME`, `DB_USER`, and `DB_PASSWORD`) to align with your active pgAdmin configuration.
3. **Library Dependencies:** Open your terminal and install the core vector rendering and transaction pipeline extensions by executing:
```bash
   pip install customtkinter psycopg2-binary
```

#### Option B: Isolated Docker Deployment
If you prefer to run the entire stack (including both the database instance and the frontend application) within an isolated containerized environment without local Python or PostgreSQL installations:

* **Active Container Daemon:** Ensure that **Docker Desktop** is installed and running on your system.
* **Pre-configured Orchestration:** All port mappings, credentials, and dependency structures are pre-synchronized within the deployment configuration files.

#### Execution and Navigation Workflow
The platform is hierarchically structured and can be launched via two alternative methods depending on your selected prerequisite path:

##### Running via Option A (Native Environment)
The system must always be launched from the main initialization script 📜 **[View `main.py`](DBProject325710218_325772598/Stage5/CodeSystem/main.py)**. Run the following command inside your environment terminal:
```bash
python main.py

##### Running via Option B (Docker Desktop)
To automatically orchestrate, build, and launch the unified application containers, open your terminal and run:

```bash
cd Stage5/CodeSystem
docker-compose up --build
```
---

Upon launching, the system displays a secure gatekeeper interface (Role Selection Screen). Users can branch into two isolated pathways:

* **Customer Portal:** Tailored explicitly for customer operations. Authenticate using an existing integer key (e.g., 1) to browse packages, book single flights, or audit order histories.
* **Manager Dashboard:** Grants full data administration access. Allows database administrators to manage tables, trigger batch processes, or evaluate analytical indicators.

---

#### What the Customer Sees (Customer Portal):
* **Personal Profile Panel:** Displays the authenticated customer's profile data (Full Name, Phone, Email, Country, and Passport Number) fetched directly from the database.
* **Travel Package Booking Engine:** Allows the user to select a package name and dynamically view its available date options, pricing, and the complete linked flight route.
* **Independent Flight Booking Module:** Allows the user to select a standalone flight route, specify passenger counts, select a payment method, and automatically generate linked booking and payment records.
* **Live Booking Ledger:** A centralized personal summary table tracking all the customer's historical and active bookings, flight destinations, vacation packages, and their live payment statuses.

#### What the Manager Sees (Manager Dashboard):

##### Data Administration Tables (Full CRUD Operations) split into 3 distinct categories:
* **Customers & Bookings:** Full management of customer profiles, booking schedules (featuring automated ID increments and safe constraint deletion), and global customer payment transactions.
* **Flights & Logistics:** Full management of flight routes, pilot records, active fleet aircraft, destination airports, and the flight operations relationship bridge table.
* **Packages & Agents:** Full management of promotional travel packages, package destination tracking, hotel registries, and professional travel agent profiles.

##### Advanced Reports, Functions, and Procedures Control Center:
* **Business Queries:** Execution of complex relational and parameterized analytical queries at the click of a button, guided by dynamic parameter input cards featuring italicized help notations.
* **Functions:** Triggering of advanced analytical logic (utilizing explicit cursors) that dynamically processes metrics like customer monetary distributions or high-value sales indicators.
* **Procedures:** Batch processing modules that actively update transaction entries or auto-assign workflows, showing a real-time, side-by-side data grid comparison ("Old Price vs. New Price") alongside integrated `program_log` audit trails.


### Implementation Methodology and Development Tools

#### Development Tools & Technological Stack
* **Integrated Development Environment (IDE):** The entire application source code was engineered, refactored, and compiled using **JetBrains PyCharm**, utilizing isolated virtual python environments (`.venv`) to ensure total package compatibility and version uniformity.
* **Graphical Interface Architecture (UI/UX):** The desktop visual layer was developed by merging Python’s native **Tkinter** layout engine with the modern **CustomTkinter (ctk)** extension framework. This architectural setup allowed the implementation of fluid vector scaling, symmetric window structures, an elegant dark/light theme palette (Deep Blue), and sleek custom-rendered vector canvas scrollbars (`CTkScrollbar`).
* **Database Driver & Connectivity:** Real-time client-to-server data streams and transactional operations are handled securely against the **PostgreSQL** database server using the official **psycopg2** driver, providing total mitigation against SQL Injection vulnerabilities.

#### Implementation Methodology & System Design
* **Separation of Concerns & User-Centric Design:** Built on a reliable Client-Server architecture, the system enforces a strict operational separation between two user paradigms. The **Customer Portal** focuses purely on a smooth, intuitive transaction experience, while the **Manager Dashboard** is structured as a powerful administrative command hub with full system capabilities.
* **Abstract View Rendering (Data Decoupling):** To meet the project guidelines requiring that database foreign keys and strict integer IDs be hidden from end-users, all dataset pipelines were heavily refactored. By executing complex relational `LEFT JOIN` queries at runtime, the system translates digital primary identifiers into clear, human-readable strings (such as hotel names, exact departure/destination cities, and airplane models) directly inside the interface.
* **Data Integrity & Active Audit Verification:** All CRUD operations and data-handling screens were developed with a strict focus on database constraint rules. The application features active exception fallback blocks that prevent users from deleting active parent keys referenced elsewhere in the schema (such as blocking a customer's deletion if they have active reservations). Furthermore, advanced database procedures are backed by analytical side-by-side grids ("Old Price vs. New Price") and real-time transaction tracking fetched directly from the database `program_log` table.

### Application Screenshots and Functional Breakdown
#### Introduction & Visual Overview
This section showcases the live deployment of the **SkyBound** application, illustrating how the Graphical User Interface (GUI) integrates with the database layer. All subsequent screenshots were captured in real time directly from the execution environment and display authentic live records fetched, processed, and updated across the system's underlying tables, functions, and procedures. The interface layout strictly adheres to modern UI/UX design principles, utilizing balanced vector geometry and sleek scrollbars to eliminate visual distortion while maintaining architectural uniformity.
All application runtime screenshots displayed below can be found directly within the project repository under the following directory path:📁  **[View `Screenshots`](DBProject325710218_325772598/Stage5/Screenshots)**

#### Gateway Authentication & Role Selection Interface
Upon launching the application, the system presents the central access control window. This interface functions as an architectural gateway, allowing users to branch into their required operational role and workspace:

* **Customer Portal:** Dedicated strictly for customer-facing operations. For evaluation convenience and a seamless user experience, the Customer ID input field is pre-configured with a default value of `1`. This allows immediate, one-click access to the first customer profile inside the active database without requiring manual entry, though any valid alternative ID can be evaluated.
* **Manager Dashboard:** Designed to grant unrestricted access for database administrators. Clicking this button safely routes the user directly to the centralized data command hub, structural table grids (Full CRUD), and advanced script processing tools.

![Role Selection Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20230455.png)

#### Customer Portal View
The Customer Portal provides a personalized environment designed for retail users. The application dynamically queries records based on the authenticated Customer ID passed from the gateway layer. The visual workspace is organized as follows:

##### 1. Profile Information & Travel Package Booking Engine
* **Customer Details Panel:** The left section displays complete, live-queried database fields corresponding to the logged-in user profile, including Full Name, Contact Details, Country of Origin, Passport Number, and Date of Birth.
* **Dynamic Package Engine:** The right section features an interactive drop-down menu allowing users to filter travel packages. Selecting a package name updates a scrollable container showing available departure dates, standalone pricing, and a human-readable flight itinerary route (e.g., converting IDs into clean directional pathways like `Jerusalem → Busdi`). Users can define a custom passenger count and execute database insertions using the dedicated purple submission button.

![Customer Profile and Package Panel](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20230504.png)

---

##### 2. Independent Flight Engine & Real-Time Booking Ledger
* **Standalone Flight Module:** Positioned at the top, this layout provides a clean option to order individual flights without an encompassing vacation bundle. Selecting a flight path dynamically reveals underlying pricing schedules, departure timestamps, and operating airlines. Users can explicitly configure the transaction status, payment gateway method (e.g., Credit Card, PayPal), and passenger counts before committing the data.
* **Live History Spreadsheet Grid:** Located at the base of the terminal window, this view runs a relational multi-table `LEFT JOIN` query to present a unified historical ledger of all transactions belonging to the user. Instead of cryptic database foreign keys, it renders clear textual identifiers representing flight vectors, promotional package names, exact payment balances, and chronological scheduling data.

![Standalone Flight and Booking History Ledger](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20230518.png)

#### Manager Dashboard View

The Manager Dashboard functions as the centralized command, control, and operational hub of the application. This specialized interface is engineered to grant database administrators an all-encompassing operational view and immediate access to every underlying entity within the transactional PostgreSQL database. The interface is meticulously organized into three symmetrical layout columns managing complete CRUD operations, complemented by advanced control and navigation triggers at the base:

##### Core Administration Modules:
1. **Customers & Bookings:** Manages all user-facing relational transactions and client profiles. It contains direct gateway buttons to the Customer Profiler (`Manage Customers`), order reservation logic (`Manage Bookings`), and the global accounting tracker (`Customer Payments`).
2. **Flights & Logistics:** Oversees fleet infrastructure, scheduling, and personnel allocation. This panel manages the global airline roster (`Flight Schedule`), aviator profiles (`Manage Pilots`), fleet tracking records (`Manage Aircraft`), airport vectors (`Flight Destinations`), and the active operator relationship matrix (`Flight Operations`).
3. **Packages & Agents:** Directs the promotional bundling and hospitality structures of the enterprise. It controls complex vacation package builders (`Travel Packages`), target locations (`Package Destinations`), partner accommodation registries (`Hotel Management`), and company travel representative profiles (`Travel Agents`).

##### System Navigation & Control Actions:
* **Open Reports & Advanced Actions Dashboard:** A prominent, full-width action button that transitions the administrator into the backend analytics console, custom script fields, stored procedures, and function triggers.
* **Back to Role Selection:** A safe session navigation widget that exits the administrator command hub and securely returns the user to the gateway access screen.

![Manager Dashboard Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20230607.png)

#### 1. Customers & Bookings Core Modules

This subsection details the three fundamental data management panels that comprise the first operational column of the Manager Dashboard. Built upon a versatile, single-inheritance template (`generic_crud_screen.py`), these interfaces provide a standardized layout for complete database CRUD (Create, Read, Update, Delete) transactions:

##### A. Customer Directory Window
* **Interface Overview:** This administrative table window displays the global customer registry of the enterprise. It organizes and tracks primary profile attributes including a unique Customer ID, First Name, Last Name, Phone Number, Email Address, Country, Passport Number, and Birth Date.
* **Control Triggers:** The user can query specific records instantly using the top-level string filter box (`Find & Focus`). Colored action buttons at the base handle record modifications: adding new clients (triggering automatic serial ID increments), updating chosen records (safely blocking mutations to the unique Primary Key), and a safe deletion utility fortified with constraint-handling logic to prevent database exceptions (such as blocking a client's removal if they have active bookings).

![Customer Directory Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232543.png)

---

##### B. Booking Management Window
* **Interface Overview:** This view monitors the master ledger of all flight and travel package operations processed by the company.
* **Abstract Key Masking (Constraint Hiding):** In strict compliance with project guidelines requiring that underlying system foreign keys and numeric identifiers remain hidden from view, this window implements an elegant abstraction layer. By evaluating multi-table `LEFT JOIN` operations at runtime, raw integers are translated into clear, human-readable data: the customer's full string name instead of a numeric key, a literal flight itinerary showing departure and landing vectors paired with a scheduling timestamp (e.g., `Barcelona → Toronto | 2026-06-16`), alongside explicit package names, transaction balances, and total traveler volumes.

![Booking Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232555.png)

---

##### C. Payment Management Window
* **Interface Overview:** This operational registry controls accounting transactions tied to system orders.
* **Data Fields:** The display grid charts the internal Payment ID, the selected transactional medium (such as PayPal, Credit Card, or Cash), the precise financial amount, the chronological date of processing, and the current clearance status. This permits the administrator to monitor operational revenue, alter accounting parameters, and handle financial entries with immediate transactional commits to the server.

![Payment Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232607.png)

#### 2. Flights & Logistics Core Modules

This subsection details the five administrative control panels that comprise the operational backbone of the Manager Dashboard. These interfaces oversee air fleet infrastructure, pilot rosters, geographical data, and real-time scheduling:

##### A. Flight Management Window
* **Interface Overview:** This window displays the centralized global flight schedule of the company. The grid keeps track of core operational timelines, including unique Flight IDs, exact departure dates and times, and expected arrival dates and times.
* **Abstract Key Masking (Constraint Hiding):** In strict compliance with project specifications requiring that low-level foreign keys be concealed from the user interface, relational data is dynamically mapped to clear textual definitions. The screen renders full aircraft names (`Aircraft Type`), geographical origin boundaries (`Origin`), clear landing endpoints (`Final Destination`), and the contracted partner carrier (`Airline`).

![Flight Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232620.png)

---

##### B. Pilot Management Window
* **Interface Overview:** This workspace acts as the master directory for the enterprise's authorized cockpit crews.
* **Data Fields & Management:** Each profile tracks an internal Pilot ID, Full Name, verified Phone number, active License Number, total Years of Experience, and current deployment status (e.g., Active, Inactive, On Leave), enabling rapid workforce adjustments.

![Pilot Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232630.png)

---

##### C. Aircraft Fleet Management Window
* **Interface Overview:** This interface supervises the mechanical fleet and asset registry of the aviation network.
* **Data Fields & Management:** The display structure inventories the unique Aircraft ID, maximum seating capacity (`Seat Count`), manufacturing aerospace firm (`Aircraft Type`), production year, and exact commercial model layout (e.g., `787-9 Dreamliner`).

![Aircraft Fleet Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232642.png)

---

##### D. Destination Management Window
* **Interface Overview:** This registry manages the structural geographic nodes and global route map of the enterprise.
* **Data Fields & Management:** The database grid lists unique Destination IDs, brief travel overviews (`Description`), standard City labels, and sovereign Country data. This table serves as a foundational entity referenced by both flight vectors and custom vacation packages.

![Destination Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232654.png)

---

##### E. Flight Operations Relationship Bridge
* **Interface Overview:** This specialized screen monitors the underlying cross-reference intersection table (Many-to-Many relationship) matching aviators to specific flight legs.
* **Abstract Key Masking Enforcement:** As strictly mandated, this bridge interface maps complex intersection rows entirely using clear text descriptors without relying on raw integer IDs. The `Pilot` column presents a concatenated string of name, status, and credentials, while the `Flight` column displays the full routing path alongside its distinct scheduling timestamp (e.g., `Rome → Dubai | 2027-03-03 04:02:15`).

![Flight Operations Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232707.png)

#### 3. Packages & Agents Core Modules

This subsection details the four administrative control panels that comprise the third operational column of the Manager Dashboard. These interfaces handle the enterprise's promotional vacation bundling, partner hospitality networks, and travel representative profiles:

##### A. Travel Package Management Window
* **Interface Overview:** This workspace tracks the active catalog of promotional travel bundles. The grid charts primary package records, including unique Package IDs, Package Names, explicit start and end dates, and base pricing structures.
* **Abstract Key Masking (Constraint Hiding):** In strict compliance with project constraints requiring that raw database foreign keys remain hidden from users, the Hotel and Flight fields (`Hotel & Location` and `Linked Flight Route`) are completely abstracted. They dynamically display human-readable text labels or proper default markers instead of showing raw integer keys.

![Travel Package Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232721.png)

---

##### B. Package Destinations Relationship Bridge
* **Interface Overview:** This cross-reference interface displays the active junction table mapping specific destination nodes to their respective promotional travel packages.
* **Abstract Key Masking Enforcement:** As explicitly mandated by the system requirements, this layout routes and maps intersection rows using fully concatenated text descriptors rather than raw database IDs. The `Package` column renders a detailed string containing the package name, date boundaries, and price (e.g., `Acoustic Guitar | 2026-06-17 - 2026-06-24 | $10.00`), while the `Destination` column translates the foreign key into a clear City and Country string (e.g., `Busdi, Philippines`).

![Package Destinations Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232738.png)

---

##### C. Hotels Management Window
* **Interface Overview:** This database grid supervises partner accommodations and lodging facilities established across international sectors.
* **Data Fields & Management:** The display structure registers the distinct Hotel ID, commercial Hotel Name, star Rating, Price Per Night, and geographic location boundaries (`Location`), enabling quick pricing updates and inventory modifications.

![Hotels Management Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232750.png)

---

##### D. Travel Agents Directory Window
* **Interface Overview:** This terminal dashboard indexes authorized sales representatives and enterprise personnel profiles.
* **Data Fields & Management:** The centralized table lists the internal Agent ID, First Name, Last Name, professional Email Address, and verified Phone Number, allowing administrators to execute rapid filters and update staff files seamlessly.

![Travel Agents Directory Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232759.png)

#### 4. Reports, Functions & Procedures Console View

The Advanced Actions Dashboard serves as the central analytical command suite and transaction audit module of the system. This dedicated interface unifies all business-logic scripts, complex PostgreSQL stored procedures, custom functions, and operational logging under a single control board. The window utilizes a scrollable left-hand control column for query selection, paired with an instructional main dashboard layout engineered to demonstrate active database state changes step-by-step.

##### A. Parametric Business Queries Panel
* **Automated Data Retrieval:** As highlighted in the initial catalog view (`Screenshot 2026-06-17 232923.png`), the interface hosts 8 pre-compiled, highly optimized `SELECT` queries executable with one-click triggers (e.g., *Customers Flying to London in 2027*, *Experienced Active Boeing Pilots*, and *Most Profitable Customer Countries*).
* **Dynamic Parameter Ingestion:** Specific data filters accept input variables at runtime, such as the *Pilot Workload by Month* module, which prompts the user for a calendar month integer (1–12) before executing relational aggregation functions against the server.

![Business Queries Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232923.png)

---

##### B. Stored Database Functions & Procedures Execution Engine
* **Stored Functions Console:** Documented within the secondary terminal view (`Screenshot 2026-06-17 232937.png`), this engine triggers procedural database logic, such as compiling the comprehensive *Customer Booking Summary Report* for an inputted ID or invoking the *High Value Booking Finder* with real-time currency floor boundaries.
* **Stored Procedures & Batch Mutators:** Controls state-changing database adjustments (such as the *Auto-Assign Agents to Waiting Bookings* batch process and the automated hotel price adjustment wizard). These procedures utilize input fields limiting batch sizes (`Max rows to process`), ensuring a controlled, testable comparison layout.

![Functions and Procedures Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232937.png)

---

##### C. Custom SQL Shell & Active Transaction Audit Logging
* **Safe Custom Manager Query Wrapper:** As shown in the final interface frame (`Screenshot 2026-06-17 232957.png`), administrators can author custom raw `SELECT` statements inside a direct text area box. The execution pipeline securely enforces read-only isolation, blocking data manipulation or structural drops to guarantee schema integrity.
* **Active Audit & Verification Controls:** Located at the base of the control column, dedicated monitoring triggers extract live diagnostic evidence straight from the database logging system. This provides immediate visibility into the `program_log` and the `customer_summary_history` tables, delivering proof of successful transactional audits and structural modification logs.

![Custom Shell and Audit Screen](DBProject325710218_325772598/Stage5/Screenshots/Screenshot%202026-06-17%20232957.png)



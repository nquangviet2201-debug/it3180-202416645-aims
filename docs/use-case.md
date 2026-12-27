# Use Case Diagram – AIMS

## Actors
- Customer
- Admin

## Use Cases
- View DVD list
- Search DVD by title
- Add DVD to cart
- Remove DVD from cart
- View cart
- Calculate total cost

@startuml
left to right direction

actor Customer
actor Admin

rectangle AIMS {
  usecase "View DVD list" as UC1
  usecase "Search DVD by title" as UC2
  usecase "Add DVD to cart" as UC3
  usecase "Remove DVD from cart" as UC4
  usecase "View cart" as UC5
  usecase "Calculate total cost" as UC6
}

Customer --> UC1
Customer --> UC2
Customer --> UC3
Customer --> UC4
Customer --> UC5
Customer --> UC6

@enduml
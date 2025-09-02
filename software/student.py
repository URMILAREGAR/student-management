import uuid
from datetime import datetime

class Student:
    def __init__(self, name, age, grade=None, email=None, phone=None):
        self.id = str(uuid.uuid4())[:8]  # Generate unique 8-character ID
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
        self.phone = phone
        self.created_at = datetime.now()
    
    def __str__(self):
        return f"Student(ID: {self.id}, Name: {self.name}, Age: {self.age}, Grade: {self.grade}, Email: {self.email}, Phone: {self.phone})"
    
    def display(self):
        """Return a formatted string for display purposes"""
        return f"{self.id} | {self.name} | Age: {self.age} | Grade: {self.grade or 'N/A'} | {self.email or 'N/A'} | {self.phone or 'N/A'}"
    
    def to_dict(self):
        """Convert student to dictionary for storage"""
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'grade': self.grade,
            'email': self.email,
            'phone': self.phone,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create student from dictionary"""
        student = cls(data['name'], data['age'], data['grade'], data['email'], data['phone'])
        student.id = data['id']
        student.created_at = data['created_at']
        return student

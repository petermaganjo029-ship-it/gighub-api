"""
GigHub API - Freelance Gig Management System
Admission Number: C027-01-2658/2024
Instructor: Backend Development - Nairobi Gig Platform
Date: July 2026
"""

# Importing required libraries for REST API development
from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid
import re

# Initialize the FastAPI application with metadata
application = FastAPI(
    title="GigHub Platform API - C027-01-2658/2024",
    description="Enterprise-grade API for managing freelance job listings in Nairobi's gig economy",
    version="2.1.0",
    docs_url="/documentation",
    redoc_url="/redoc"
)

# ================================================================
# DATA CONFIGURATION BASED ON ADMISSION NUMBER: C027-01-2658/2024
# ================================================================
# Last digit: 8 → Need 13 gigs (5 + 8)
# xxxx (2658): Even → Categories: Development, Design, Writing
# First two digits (26): ≥ 10 → Currency: USD
# ================================================================

# Allowed categories as per admission number requirements
PERMITTED_CATEGORIES = ["Development", "Design", "Writing"]
# Valid status transitions
VALID_STATUSES = ["Open", "In Progress", "Closed"]

# Initial dataset of 13 gigs with diverse examples
gig_repository = [
    {
        "gig_id": 1,
        "job_title": "Full-Stack E-Commerce Platform Development",
        "job_description": "Design and build a complete e-commerce solution using Django REST framework and React.js with payment gateway integration",
        "work_category": "Development",
        "financial_budget": 2800.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Faith Wanjiru"
    },
    {
        "gig_id": 2,
        "job_title": "Mobile Banking App UI/UX Redesign",
        "job_description": "Create modern, accessible, and user-friendly interface designs for a mobile banking application targeting the East African market",
        "work_category": "Design",
        "financial_budget": 1600.0,
        "money_currency": "USD",
        "current_status": "In Progress",
        "client_fullname": "Michael Odhiambo"
    },
    {
        "gig_id": 3,
        "job_title": "Technical Content Writing for SaaS Platform",
        "job_description": "Produce comprehensive technical documentation, API guides, and developer tutorials for a cloud-based software platform",
        "work_category": "Writing",
        "financial_budget": 950.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Susan Kemunto"
    },
    {
        "gig_id": 4,
        "job_title": "Real Estate Property Management System",
        "job_description": "Develop a property management system with tenant tracking, rent collection, maintenance requests, and financial reporting",
        "work_category": "Development",
        "financial_budget": 3200.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Peter Mwangi"
    },
    {
        "gig_id": 5,
        "job_title": "Brand Identity Design for Eco-Startup",
        "job_description": "Create comprehensive brand identity including logo, color palette, typography, and marketing collateral materials",
        "work_category": "Design",
        "financial_budget": 1100.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Grace Akinyi"
    },
    {
        "gig_id": 6,
        "job_title": "Blog Content Creation for Tech News Site",
        "job_description": "Write weekly technology news articles, product reviews, and industry analysis for a leading tech publication",
        "work_category": "Writing",
        "financial_budget": 750.0,
        "money_currency": "USD",
        "current_status": "Closed",
        "client_fullname": "James Ochieng"
    },
    {
        "gig_id": 7,
        "job_title": "Healthcare Appointment Booking API",
        "job_description": "Build RESTful API for healthcare appointment scheduling with doctor availability, patient management, and notification system",
        "work_category": "Development",
        "financial_budget": 2500.0,
        "money_currency": "USD",
        "current_status": "In Progress",
        "client_fullname": "Mary Atieno"
    },
    {
        "gig_id": 8,
        "job_title": "Social Media Marketing Graphics Package",
        "job_description": "Design engaging social media graphics, templates, and visual content for various platforms including Instagram and LinkedIn",
        "work_category": "Design",
        "financial_budget": 850.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "David Kiprop"
    },
    {
        "gig_id": 9,
        "job_title": "Academic Research Paper Editing",
        "job_description": "Provide professional editing, formatting, and proofreading services for academic research papers and journal submissions",
        "work_category": "Writing",
        "financial_budget": 600.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Elizabeth Wambui"
    },
    {
        "gig_id": 10,
        "job_title": "Food Delivery Mobile Application",
        "job_description": "Develop a cross-platform mobile app for food delivery with real-time order tracking and payment integration",
        "work_category": "Development",
        "financial_budget": 3500.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "John Njoroge"
    },
    {
        "gig_id": 11,
        "job_title": "Architectural Visualization and 3D Rendering",
        "job_description": "Create photorealistic 3D architectural renderings and walkthrough animations for real estate development projects",
        "work_category": "Design",
        "financial_budget": 2100.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Sarah Muthoni"
    },
    {
        "gig_id": 12,
        "job_title": "Grant Writing for NGO Projects",
        "job_description": "Research and write grant proposals for international NGOs focusing on community development and social impact initiatives",
        "work_category": "Writing",
        "financial_budget": 1300.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Robert Karanja"
    },
    {
        "gig_id": 13,
        "job_title": "IoT Sensor Data Analytics Platform",
        "job_description": "Develop a platform to collect, process, and visualize data from IoT sensors for agricultural monitoring applications",
        "work_category": "Development",
        "financial_budget": 4000.0,
        "money_currency": "USD",
        "current_status": "Open",
        "client_fullname": "Catherine Wangari"
    }
]

# ================================================================
# PYDANTIC MODELS FOR DATA VALIDATION
# ================================================================

class NewGigSchema(BaseModel):
    """Model for creating new freelance gig postings"""
    title: str = Field(
        min_length=5, 
        max_length=100,
        description="Concise title of the freelance opportunity"
    )
    description: str = Field(
        min_length=20, 
        max_length=500,
        description="Detailed description of the job requirements and scope"
    )
    category: str = Field(
        description="Work category must match the assigned platform categories"
    )
    budget: float = Field(
        gt=0,
        description="Financial compensation for the gig in USD"
    )
    client_name: str = Field(
        min_length=2, 
        max_length=50,
        description="Full name of the client posting the gig"
    )
    
    @validator('category')
    def validate_work_category(cls, value):
        """Ensure the category is from the permitted list"""
        if value not in PERMITTED_CATEGORIES:
            valid_options = ', '.join(PERMITTED_CATEGORIES)
            raise ValueError(f'Category must be selected from: {valid_options}')
        return value
    
    @validator('budget')
    def validate_financial_budget(cls, value):
        """Ensure budget is a realistic positive amount"""
        if value <= 0:
            raise ValueError('Budget must be a positive amount')
        if value > 100000:
            raise ValueError('Budget exceeds maximum allowed amount')
        return value
    
    class Config:
        schema_extra = {
            "example": {
                "title": "Build a Mobile App",
                "description": "Develop a cross-platform mobile app for a local business",
                "category": "Development",
                "budget": 2000.0,
                "client_name": "Jane Muthoni"
            }
        }

class GigUpdateSchema(BaseModel):
    """Model for updating existing gig information"""
    budget: Optional[float] = Field(
        None,
        gt=0,
        description="Updated budget amount"
    )
    status: Optional[str] = Field(
        None,
        description="Current progress status of the gig"
    )
    
    @validator('status')
    def validate_work_status(cls, value):
        """Ensure status is one of the valid options"""
        if value is not None and value not in VALID_STATUSES:
            valid_options = ', '.join(VALID_STATUSES)
            raise ValueError(f'Status must be one of: {valid_options}')
        return value
    
    @validator('budget')
    def validate_updated_budget(cls, value):
        """Validate budget is positive and reasonable"""
        if value is not None and value <= 0:
            raise ValueError('Budget must be a positive amount')
        if value is not None and value > 100000:
            raise ValueError('Budget exceeds maximum allowed amount')
        return value

# ================================================================
# HELPER FUNCTIONS
# ================================================================

def find_gig_by_identifier(gig_identifier: int) -> tuple:
    """
    Locate a gig in the repository by its unique identifier.
    Returns (index_position, gig_data) or (None, None) if not found.
    """
    for position, gig_entry in enumerate(gig_repository):
        if gig_entry["gig_id"] == gig_identifier:
            return position, gig_entry
    return None, None

def generate_next_id() -> int:
    """Generate the next available gig identifier"""
    if not gig_repository:
        return 1
    return max(gig["gig_id"] for gig in gig_repository) + 1

# ================================================================
# API ENDPOINTS
# ================================================================

@application.get("/")
async def platform_home():
    """Root endpoint showing platform information"""
    return {
        "service": "GigHub Freelance Platform",
        "version": "2.1.0",
        "admission_number": "C027-01-2658/2024",
        "message": "Welcome to Nairobi's premier freelance marketplace"
    }

@application.get("/gigs")
async def retrieve_all_gigs(
    work_category: Optional[str] = Query(None, alias="category"),
    minimum_budget: Optional[float] = Query(None, alias="min_budget", ge=0),
    maximum_budget: Optional[float] = Query(None, alias="max_budget", ge=0)
):
    """
    Retrieve all available gigs with optional filtering capabilities.
    Can filter by work category and budget range.
    """
    # Start with complete repository
    matching_gigs = gig_repository.copy()
    
    # Apply category filter if provided
    if work_category:
        if work_category not in PERMITTED_CATEGORIES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid work category. Must be one of: {', '.join(PERMITTED_CATEGORIES)}"
            )
        matching_gigs = [
            gig for gig in matching_gigs 
            if gig["work_category"].lower() == work_category.lower()
        ]
    
    # Apply budget minimum filter
    if minimum_budget is not None:
        matching_gigs = [
            gig for gig in matching_gigs 
            if gig["financial_budget"] >= minimum_budget
        ]
    
    # Apply budget maximum filter
    if maximum_budget is not None:
        matching_gigs = [
            gig for gig in matching_gigs 
            if gig["financial_budget"] <= maximum_budget
        ]
    
    # Validate budget range logic
    if minimum_budget is not None and maximum_budget is not None:
        if minimum_budget > maximum_budget:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Minimum budget cannot be greater than maximum budget"
            )
    
    return matching_gigs

@application.get("/gigs/{gig_identifier}")
async def fetch_single_gig(gig_identifier: int):
    """
    Retrieve detailed information about a specific gig using its ID.
    Returns 404 error if the gig doesn't exist.
    """
    position, target_gig = find_gig_by_identifier(gig_identifier)
    
    if target_gig is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Gig with ID {gig_identifier} could not be located in the system"
        )
    
    return target_gig

@application.get("/gigs/search/")
async def search_gigs_by_title(search_term: str = Query(..., alias="q")):
    """
    Perform case-insensitive search for gigs by title.
    Returns an empty list if no matches are found.
    """
    search_results = []
    lowercase_query = search_term.lower()
    
    for gig_entry in gig_repository:
        if lowercase_query in gig_entry["job_title"].lower():
            search_results.append(gig_entry)
    
    return search_results

@application.post("/gigs", status_code=status.HTTP_201_CREATED)
async def create_new_gig(gig_data: NewGigSchema):
    """
    Post a new gig to the platform with comprehensive validation.
    Automatically sets initial status to "Open" and assigns USD currency.
    """
    # Verify category is permitted
    if gig_data.category not in PERMITTED_CATEGORIES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid category. Accepted categories: {', '.join(PERMITTED_CATEGORIES)}"
        )
    
    # Prepare new gig entry
    new_gig_entry = {
        "gig_id": generate_next_id(),
        "job_title": gig_data.title,
        "job_description": gig_data.description,
        "work_category": gig_data.category,
        "financial_budget": gig_data.budget,
        "money_currency": "USD",  # Determined by admission number
        "current_status": "Open",  # Default status for new gigs
        "client_fullname": gig_data.client_name
    }
    
    # Add to repository
    gig_repository.append(new_gig_entry)
    
    return {
        "success": True,
        "message": "New gig successfully created",
        "created_gig": new_gig_entry
    }

@application.put("/gigs/{gig_identifier}")
async def modify_existing_gig(
    gig_identifier: int,
    update_data: GigUpdateSchema
):
    """
    Update a gig's budget or status. Only provided fields are updated.
    Returns 404 if the gig doesn't exist.
    """
    position, existing_gig = find_gig_by_identifier(gig_identifier)
    
    if existing_gig is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cannot update: Gig with ID {gig_identifier} was not found"
        )
    
    # Apply budget update if provided
    if update_data.budget is not None:
        gig_repository[position]["financial_budget"] = update_data.budget
    
    # Apply status update if provided
    if update_data.status is not None:
        # Validate status value
        if update_data.status not in VALID_STATUSES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status. Must be: {', '.join(VALID_STATUSES)}"
            )
        gig_repository[position]["current_status"] = update_data.status
    
    return {
        "success": True,
        "message": "Gig details successfully updated",
        "updated_gig": gig_repository[position]
    }

@application.delete("/gigs/{gig_identifier}")
async def remove_gig_listing(gig_identifier: int):
    """
    Permanently delete a gig from the platform.
    Returns 404 if the gig doesn't exist.
    """
    position, target_gig = find_gig_by_identifier(gig_identifier)
    
    if target_gig is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cannot delete: Gig with ID {gig_identifier} was not found"
        )
    
    # Remove the gig from repository
    removed_gig = gig_repository.pop(position)
    
    return {
        "success": True,
        "message": "Gig successfully removed from platform",
        "deleted_gig": removed_gig
    }

# ================================================================
# HEALTH CHECK ENDPOINT
# ================================================================

@application.get("/health")
async def system_health_check():
    """Monitor the API's operational status"""
    return {
        "status": "operational",
        "timestamp": datetime.now().isoformat(),
        "total_gigs": len(gig_repository),
        "admission_number": "C027-01-2658/2024"
    }
// User and Auth Types
export type UserRole = 'ADMIN' | 'SUPERVISOR' | 'EMPLOYEE';

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: UserRole;
  is_active: boolean;
  created_at: string;
}

export interface LoginResponse {
  access: string;
  refresh: string;
  user: User;
}

export interface LoginRequest {
  email: string;
  password: string;
}

// Master Data Types
export interface Grade {
  id: number;
  name: string;
  code: string;
  description?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface Designation {
  id: number;
  name: string;
  code: string;
  grade: number;
  grade_name?: string;
  grade_code?: string;
  description?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface Location {
  id: number;
  name: string;
  code: string;
  address?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface EmploymentType {
  id: number;
  name: string;
  code: string;
  description?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

// Employee Types
export interface Employee {
  id: number;
  employee_id: string;
  user: User;
  grade: number;
  grade_name?: string;
  designation: number;
  designation_name?: string;
  location: number;
  location_name?: string;
  employment_type: number;
  employment_type_name?: string;
  job_start_date: string;
  status: string;
  supervisor?: number;
  supervisor_name?: string;
  job_length_years?: number;
}

// Payroll Types
export interface PayrollRun {
  id: number;
  month: number;
  year: number;
  status: 'DRAFT' | 'PENDING_APPROVAL' | 'APPROVED' | 'LOCKED' | 'REJECTED';
  created_by: number;
  created_by_name?: string;
  approved_by?: number;
  approved_by_name?: string;
  approved_at?: string;
  locked_at?: string;
  entries?: PayrollEntry[];
  total_employees?: number;
  total_amount?: number;
}

export interface PayrollEntry {
  id: number;
  payroll_run: number;
  employee: Employee;
  basic_salary: number;
  total_allowances: number;
  gross_salary: number;
  tax_amount: number;
  pf_employee: number;
  pf_employer: number;
  gratuity: number;
  loan_installment: number;
  leave_deduction: number;
  total_deductions: number;
  net_payable: number;
  days_present: number;
  days_absent: number;
  days_leave: number;
}

// API Response Types
export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

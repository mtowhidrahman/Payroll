import { LoginRequest, LoginResponse, User } from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

// Token management
export const getAccessToken = (): string | null => {
  if (typeof window === 'undefined') return null;
  return localStorage.getItem('access_token');
};

export const getRefreshToken = (): string | null => {
  if (typeof window === 'undefined') return null;
  return localStorage.getItem('refresh_token');
};

export const setTokens = (access: string, refresh: string): void => {
  if (typeof window === 'undefined') return;
  localStorage.setItem('access_token', access);
  localStorage.setItem('refresh_token', refresh);
};

export const clearTokens = (): void => {
  if (typeof window === 'undefined') return;
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  localStorage.removeItem('user');
};

export const getUser = (): User | null => {
  if (typeof window === 'undefined') return null;
  const userStr = localStorage.getItem('user');
  if (!userStr) return null;
  try {
    return JSON.parse(userStr);
  } catch {
    return null;
  }
};

export const setUser = (user: User): void => {
  if (typeof window === 'undefined') return;
  localStorage.setItem('user', JSON.stringify(user));
};

// JWT Decode (simple, for role extraction)
export const decodeToken = (token: string): { user_id?: number; role?: string; exp?: number } | null => {
  try {
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(
      atob(base64)
        .split('')
        .map((c) => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
        .join('')
    );
    return JSON.parse(jsonPayload);
  } catch {
    return null;
  }
};

export const getRoleFromToken = (): string | null => {
  const token = getAccessToken();
  if (!token) return null;
  const decoded = decodeToken(token);
  return decoded?.role || null;
};

// API Client
async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = getAccessToken();
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
    ...options.headers,
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    // Token expired or invalid
    clearTokens();
    if (typeof window !== 'undefined') {
      window.location.href = '/login';
    }
    throw new Error('Unauthorized');
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'An error occurred' }));
    throw new Error(error.detail || error.message || 'Request failed');
  }

  return response.json();
}

// Auth API
export const authApi = {
  login: async (credentials: LoginRequest): Promise<LoginResponse> => {
    const response = await apiRequest<LoginResponse>('/auth/login/', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
    setTokens(response.access, response.refresh);
    setUser(response.user);
    return response;
  },

  logout: (): void => {
    clearTokens();
  },

  getCurrentUser: async (): Promise<User> => {
    return apiRequest<User>('/auth/me/');
  },

  refreshToken: async (): Promise<{ access: string }> => {
    const refresh = getRefreshToken();
    if (!refresh) throw new Error('No refresh token');
    return apiRequest<{ access: string }>('/auth/token/refresh/', {
      method: 'POST',
      body: JSON.stringify({ refresh }),
    });
  },
};

// Master Data API
export const masterDataApi = {
  grades: {
    list: async (params?: { is_active?: boolean; search?: string }): Promise<any> => {
      const query = new URLSearchParams();
      if (params?.is_active !== undefined) query.append('is_active', String(params.is_active));
      if (params?.search) query.append('search', params.search);
      return apiRequest(`/master-data/grades/?${query.toString()}`);
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/master-data/grades/${id}/`);
    },
    create: async (data: Partial<any>): Promise<any> => {
      return apiRequest('/master-data/grades/', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    },
    update: async (id: number, data: Partial<any>): Promise<any> => {
      return apiRequest(`/master-data/grades/${id}/`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    },
    delete: async (id: number): Promise<void> => {
      return apiRequest(`/master-data/grades/${id}/`, {
        method: 'DELETE',
      });
    },
  },

  designations: {
    list: async (params?: { grade?: number; is_active?: boolean; search?: string }): Promise<any> => {
      const query = new URLSearchParams();
      if (params?.grade) query.append('grade', String(params.grade));
      if (params?.is_active !== undefined) query.append('is_active', String(params.is_active));
      if (params?.search) query.append('search', params.search);
      return apiRequest(`/master-data/designations/?${query.toString()}`);
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/master-data/designations/${id}/`);
    },
    create: async (data: Partial<any>): Promise<any> => {
      return apiRequest('/master-data/designations/', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    },
    update: async (id: number, data: Partial<any>): Promise<any> => {
      return apiRequest(`/master-data/designations/${id}/`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    },
    delete: async (id: number): Promise<void> => {
      return apiRequest(`/master-data/designations/${id}/`, {
        method: 'DELETE',
      });
    },
  },

  locations: {
    list: async (params?: { is_active?: boolean; search?: string }): Promise<any> => {
      const query = new URLSearchParams();
      if (params?.is_active !== undefined) query.append('is_active', String(params.is_active));
      if (params?.search) query.append('search', params.search);
      return apiRequest(`/master-data/locations/?${query.toString()}`);
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/master-data/locations/${id}/`);
    },
    create: async (data: Partial<any>): Promise<any> => {
      return apiRequest('/master-data/locations/', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    },
    update: async (id: number, data: Partial<any>): Promise<any> => {
      return apiRequest(`/master-data/locations/${id}/`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    },
    delete: async (id: number): Promise<void> => {
      return apiRequest(`/master-data/locations/${id}/`, {
        method: 'DELETE',
      });
    },
  },

  employmentTypes: {
    list: async (params?: { is_active?: boolean; search?: string }): Promise<any> => {
      const query = new URLSearchParams();
      if (params?.is_active !== undefined) query.append('is_active', String(params.is_active));
      if (params?.search) query.append('search', params.search);
      return apiRequest(`/master-data/employment-types/?${query.toString()}`);
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/master-data/employment-types/${id}/`);
    },
    create: async (data: Partial<any>): Promise<any> => {
      return apiRequest('/master-data/employment-types/', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    },
    update: async (id: number, data: Partial<any>): Promise<any> => {
      return apiRequest(`/master-data/employment-types/${id}/`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    },
    delete: async (id: number): Promise<void> => {
      return apiRequest(`/master-data/employment-types/${id}/`, {
        method: 'DELETE',
      });
    },
  },
};

// Employee API
export const employeeApi = {
  list: async (): Promise<any> => {
    return apiRequest('/employees/employees/');
  },
  get: async (id: number): Promise<any> => {
    return apiRequest(`/employees/employees/${id}/`);
  },
  myProfile: async (): Promise<any> => {
    return apiRequest('/employees/employees/my_profile/');
  },
  subordinates: async (): Promise<any> => {
    return apiRequest('/employees/employees/subordinates/');
  },
};

// Payroll API
export const payrollApi = {
  runs: {
    list: async (): Promise<any> => {
      return apiRequest('/payroll/payroll-runs/');
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/payroll/payroll-runs/${id}/`);
    },
    create: async (month: number, year: number): Promise<any> => {
      return apiRequest('/payroll/payroll-runs/create_run/', {
        method: 'POST',
        body: JSON.stringify({ month, year }),
      });
    },
    approve: async (id: number): Promise<any> => {
      return apiRequest(`/payroll/payroll-runs/${id}/approve/`, {
        method: 'POST',
      });
    },
    lock: async (id: number): Promise<any> => {
      return apiRequest(`/payroll/payroll-runs/${id}/lock/`, {
        method: 'POST',
      });
    },
    recalculate: async (id: number): Promise<any> => {
      return apiRequest(`/payroll/payroll-runs/${id}/recalculate/`, {
        method: 'POST',
      });
    },
  },
  entries: {
    list: async (params?: { payroll_run?: number }): Promise<any> => {
      const query = new URLSearchParams();
      if (params?.payroll_run) query.append('payroll_run', String(params.payroll_run));
      return apiRequest(`/payroll/payroll-entries/?${query.toString()}`);
    },
    get: async (id: number): Promise<any> => {
      return apiRequest(`/payroll/payroll-entries/${id}/`);
    },
  },
};

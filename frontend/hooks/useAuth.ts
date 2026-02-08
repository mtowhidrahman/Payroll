'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { getUser, getRoleFromToken, authApi, User, UserRole } from '@/lib/api';

export function useAuth() {
  const [user, setUser] = useState<User | null>(null);
  const [role, setRole] = useState<UserRole | null>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    const currentUser = getUser();
    const currentRole = getRoleFromToken() as UserRole | null;

    if (currentUser && currentRole) {
      setUser(currentUser);
      setRole(currentRole);
    } else {
      // Try to fetch current user from API
      authApi
        .getCurrentUser()
        .then((userData) => {
          setUser(userData);
          setRole(userData.role);
        })
        .catch(() => {
          authApi.logout();
          router.push('/login');
        })
        .finally(() => setLoading(false));
      return;
    }

    setLoading(false);
  }, [router]);

  const logout = () => {
    authApi.logout();
    setUser(null);
    setRole(null);
    router.push('/login');
  };

  return { user, role, loading, logout };
}

export function useRequireAuth(requiredRole?: UserRole) {
  const { user, role, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading) {
      if (!user || !role) {
        router.push('/login');
        return;
      }

      if (requiredRole && role !== requiredRole) {
        router.push('/dashboard');
      }
    }
  }, [user, role, loading, requiredRole, router]);

  return { user, role, loading };
}

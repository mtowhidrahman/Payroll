'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { getRoleFromToken } from '@/lib/api';

export default function Dashboard() {
  const router = useRouter();

  useEffect(() => {
    const role = getRoleFromToken();
    if (role === 'ADMIN') {
      router.push('/dashboard/admin');
    } else if (role === 'SUPERVISOR') {
      router.push('/dashboard/supervisor');
    } else if (role === 'EMPLOYEE') {
      router.push('/dashboard/employee');
    } else {
      router.push('/login');
    }
  }, [router]);

  return <div>Redirecting...</div>;
}

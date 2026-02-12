import cx_Oracle
from config.database import db

class EmployeeModel:
    """Employee model for database operations"""
    
    def create(self, name, email, department, role, hire_date, salary):
        """Create a new employee"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                INSERT INTO EMPLOYEES (name, email, department, role, hire_date, salary)
                VALUES (:name, :email, :department, :role, TO_DATE(:hire_date, 'YYYY-MM-DD'), :salary)
                RETURNING id INTO :employee_id
                """,
                name=name,
                email=email,
                department=department,
                role=role,
                hire_date=hire_date,
                salary=salary,
                employee_id=cursor.var(cx_Oracle.NUMBER)
            )
            db.commit()
            employee_id = cursor.getvalue(cursor.bindvars['employee_id'])
            return int(employee_id.getvalue()[0])
        except cx_Oracle.Error as error:
            db.rollback()
            raise
        finally:
            cursor.close()
    
    def find_all(self, department=None, role=None, search=None):
        """Find all employees with optional filters"""
        cursor = db.get_cursor()
        try:
            query = """
                SELECT id, name, email, department, role,
                       TO_CHAR(hire_date, 'YYYY-MM-DD') as hire_date,
                       salary, created_at, updated_at
                FROM EMPLOYEES
                WHERE 1=1
            """
            params = {}
            
            if department:
                query += " AND department = :department"
                params['department'] = department
            
            if role:
                query += " AND role = :role"
                params['role'] = role
            
            if search:
                query += " AND (LOWER(name) LIKE LOWER(:search) OR LOWER(email) LIKE LOWER(:search))"
                params['search'] = f'%{search}%'
            
            query += " ORDER BY created_at DESC"
            
            cursor.execute(query, **params)
            rows = cursor.fetchall()
            
            employees = []
            for row in rows:
                employees.append({
                    'id': row[0],
                    'name': row[1],
                    'email': row[2],
                    'department': row[3],
                    'role': row[4],
                    'hire_date': row[5],
                    'salary': float(row[6]),
                    'created_at': row[7].isoformat() if row[7] else None,
                    'updated_at': row[8].isoformat() if row[8] else None
                })
            
            return employees
        finally:
            cursor.close()
    
    def find_by_id(self, employee_id):
        """Find employee by ID"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                SELECT id, name, email, department, role,
                       TO_CHAR(hire_date, 'YYYY-MM-DD') as hire_date,
                       salary, created_at, updated_at
                FROM EMPLOYEES
                WHERE id = :employee_id
                """,
                employee_id=employee_id
            )
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'email': row[2],
                    'department': row[3],
                    'role': row[4],
                    'hire_date': row[5],
                    'salary': float(row[6]),
                    'created_at': row[7].isoformat() if row[7] else None,
                    'updated_at': row[8].isoformat() if row[8] else None
                }
            return None
        finally:
            cursor.close()
    
    def find_by_email(self, email):
        """Find employee by email"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                SELECT id, name, email, department, role,
                       TO_CHAR(hire_date, 'YYYY-MM-DD') as hire_date,
                       salary
                FROM EMPLOYEES
                WHERE email = :email
                """,
                email=email
            )
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'email': row[2],
                    'department': row[3],
                    'role': row[4],
                    'hire_date': row[5],
                    'salary': float(row[6])
                }
            return None
        finally:
            cursor.close()
    
    def update(self, employee_id, name, email, department, role, hire_date, salary):
        """Update employee"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                UPDATE EMPLOYEES
                SET name = :name,
                    email = :email,
                    department = :department,
                    role = :role,
                    hire_date = TO_DATE(:hire_date, 'YYYY-MM-DD'),
                    salary = :salary
                WHERE id = :employee_id
                """,
                name=name,
                email=email,
                department=department,
                role=role,
                hire_date=hire_date,
                salary=salary,
                employee_id=employee_id
            )
            db.commit()
            return cursor.rowcount > 0
        except cx_Oracle.Error as error:
            db.rollback()
            raise
        finally:
            cursor.close()
    
    def delete(self, employee_id):
        """Delete employee"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                "DELETE FROM EMPLOYEES WHERE id = :employee_id",
                employee_id=employee_id
            )
            db.commit()
            return cursor.rowcount > 0
        except cx_Oracle.Error as error:
            db.rollback()
            raise
        finally:
            cursor.close()
    
    def get_statistics(self):
        """Get employee statistics"""
        cursor = db.get_cursor()
        try:
            # Total employees
            cursor.execute("SELECT COUNT(*) FROM EMPLOYEES")
            total_employees = cursor.fetchone()[0]
            
            # Employees by department
            cursor.execute("""
                SELECT department, COUNT(*) as count
                FROM EMPLOYEES
                GROUP BY department
                ORDER BY count DESC
            """)
            by_department = [{'department': row[0], 'count': row[1]} for row in cursor.fetchall()]
            
            # Employees by role
            cursor.execute("""
                SELECT role, COUNT(*) as count
                FROM EMPLOYEES
                GROUP BY role
                ORDER BY count DESC
            """)
            by_role = [{'role': row[0], 'count': row[1]} for row in cursor.fetchall()]
            
            # Average salary
            cursor.execute("SELECT AVG(salary) FROM EMPLOYEES")
            avg_salary_result = cursor.fetchone()[0]
            avg_salary = float(avg_salary_result) if avg_salary_result else 0
            
            # Recent hires (last 30 days)
            cursor.execute("""
                SELECT COUNT(*)
                FROM EMPLOYEES
                WHERE hire_date >= SYSDATE - 30
            """)
            recent_hires = cursor.fetchone()[0]
            
            return {
                'total_employees': total_employees,
                'by_department': by_department,
                'by_role': by_role,
                'average_salary': round(avg_salary, 2),
                'recent_hires': recent_hires
            }
        finally:
            cursor.close()

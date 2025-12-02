CREATE TABLE IF NOT EXISTS exams (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    dept_codes TEXT[] DEFAULT '{}',
    exam_date TIMESTAMP NOT NULL,
    halls TEXT[] DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    full_name TEXT NOT NULL,
    dept TEXT NOT NULL,
    hall_ticket TEXT,
    hall_id TEXT,
    seat_no TEXT
);

CREATE TABLE IF NOT EXISTS attendance_records (
    id SERIAL PRIMARY KEY,
    exam_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    qr_scanned BOOLEAN DEFAULT FALSE,
    manual_mark BOOLEAN DEFAULT FALSE,
    status TEXT DEFAULT 'ABSENT'
);

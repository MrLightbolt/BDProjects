CREATE TABLE IF NOT EXISTS "Students" (
	"studentID" INTEGER NOT NULL UNIQUE,
	"Name" VARCHAR NOT NULL,
	"lastName" VARCHAR NOT NULL,
	"fatherName" VARCHAR,
	"birthday" DATE,
	"phone" VARCHAR,
	PRIMARY KEY("studentID")
);

CREATE TABLE IF NOT EXISTS "Professors" (
	"professorID" INTEGER NOT NULL UNIQUE,
	"Name" VARCHAR,
	"lastName" VARCHAR,
	"fatherName" VARCHAR,
	"birthday" DATE,
	"phone" VARCHAR,
	"departmentID" INTEGER NOT NULL UNIQUE,
	PRIMARY KEY("professorID"),
	FOREIGN KEY ("departmentID") REFERENCES "Departments"("departmentID")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "Departments" (
	"departmentID" INTEGER NOT NULL UNIQUE,
	"departmentName" VARCHAR NOT NULL,
	"description" TEXT,
	"dep_bossID" INTEGER NOT NULL,
	PRIMARY KEY("departmentID"),
	FOREIGN KEY ("dep_bossID") REFERENCES "Professors"("professorID")
	ON UPDATE SET NULL ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS "Courses" (
	"courseID" INTEGER NOT NULL UNIQUE,
	"courseName" VARCHAR NOT NULL,
	"courseDescription" TEXT,
	"courseTime" INTEGER NOT NULL,
	"professorID" INTEGER NOT NULL,
	PRIMARY KEY("courseID"),
	FOREIGN KEY ("professorID") REFERENCES "Professors"("professorID")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("courseID") REFERENCES "Students&Courses"("courseID")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "Students&Homeworks" (
	"studentID" INTEGER NOT NULL UNIQUE,
	"homeworkID" INTEGER NOT NULL,
	"mark" INTEGER,
	PRIMARY KEY("studentID", "homeworkID"),
	FOREIGN KEY ("studentID") REFERENCES "Students"("studentID")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("homeworkID") REFERENCES "Homeworks"("homeworkID")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "Homeworks" (
	"homeworkID" INTEGER NOT NULL UNIQUE,
	"homeworkDescription" TEXT,
	PRIMARY KEY("homeworkID")
);

CREATE TABLE IF NOT EXISTS "Homeworks&Courses" (
	"homeworkID" INTEGER NOT NULL UNIQUE,
	"courseID" INTEGER NOT NULL,
	PRIMARY KEY("homeworkID", "courseID"),
	FOREIGN KEY ("homeworkID") REFERENCES "Homeworks"("homeworkID")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("courseID") REFERENCES "Courses"("courseID")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "Students&Courses" (
	"studentID" INTEGER NOT NULL UNIQUE,
	"courseID" INTEGER NOT NULL,
	"enrollmentDate" DATE NOT NULL,
	PRIMARY KEY("studentID", "courseID"),
	FOREIGN KEY ("studentID") REFERENCES "Students"("studentID")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

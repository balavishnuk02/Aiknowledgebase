"""Generate original, fictional company PDFs for the Week 2 assignment."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from textwrap import wrap

# Each document covers one distinct topic with independently authored sample facts.
RECORDS = [
('Annual leave','Employees receive 18 paid annual leave days per calendar year. Request planned leave at least 7 days in advance through the People Portal. A manager approves the request.'),
('Sick leave','Employees receive 10 sick leave days annually. Notify the team lead before the workday begins. A medical certificate is requested for more than 3 consecutive sick days.'),
('Remote work','Eligible employees may work remotely up to 2 days per week. Attend core collaboration hours from 10 AM to 3 PM. Managers approve the weekly schedule.'),
('Travel reimbursement','Submit travel claims within 15 calendar days after returning. Attach original receipts and the approved itinerary. Local taxi fares require a trip purpose.'),
('Laptop equipment','New hires receive a company laptop and charger on their first day. Report damage to IT within 24 hours. Return equipment at separation.'),
('Password policy','Use passwords of at least 14 characters and enable multifactor authentication. Never share credentials. Report suspected account compromise immediately.'),
('Data classification','Classify records as Public, Internal, Confidential or Restricted. Restricted records require encryption and approval before external sharing.'),
('Incident reporting','Report suspected security incidents to the IT helpdesk within 1 hour. Preserve relevant logs and avoid modifying affected systems until advised.'),
('Onboarding','New employees complete identity verification, orientation and security training during their first 5 business days. Their manager assigns a buddy.'),
('Offboarding','Managers submit the exit checklist 3 business days before departure. IT revokes access on the final working day. Return all company assets.'),
('Procurement','Purchases above INR 25,000 need two quotations and finance approval. Lower-value purchases require department approval and a purchase record.'),
('Expense meals','The fictional business meal reimbursement cap is INR 600 per person per day. Itemized receipts and attendee names are required.'),
('Training allowance','Employees can request up to INR 12,000 annually for approved professional courses. Obtain manager approval before enrollment.'),
('Performance review','Performance reviews occur in June and December. Employees submit self-assessments 10 days before the scheduled review meeting.'),
('Internship program','Internships run for 8 weeks in this sample company. Interns submit a weekly progress report every Friday and demonstrate a final project.'),
('Meeting etiquette','Meeting organizers circulate an agenda at least 24 hours in advance. Record decisions and action owners after the meeting.'),
('Working hours','Standard office hours are 9 AM to 6 PM Monday through Friday with a 1-hour lunch break. Flexible schedules require manager agreement.'),
('Visitor access','Visitors must sign in at reception, wear a temporary badge and remain accompanied in restricted areas. Badges are returned at exit.'),
('Emergency drills','Facilities conducts evacuation drills twice per year. Employees use marked exits and assemble at the designated outdoor meeting point.'),
('First aid','First aid kits are located near reception and on each office floor. Contact trained first aid staff during an incident.'),
('Library borrowing','Staff may borrow 3 technical books for 21 days. Renewals are available if another reader has not reserved the book.'),
('Parking','Registered employees may request one parking permit. Visitor parking requires advance booking through facilities.'),
('Internet use','Company internet access supports work and limited reasonable personal use. Do not install unauthorized software or bypass access controls.'),
('Software licensing','IT must approve new software installations. Paid licenses are assigned to named users and reviewed quarterly.'),
('Backup policy','Critical business files are backed up nightly. Recovery tests take place every quarter. Store working files in approved locations.'),
('Disaster recovery','The sample recovery time objective is 8 hours and recovery point objective is 24 hours. The recovery team rehearses annually.'),
('Customer support','Acknowledge standard customer tickets within 4 business hours. Escalate critical service outages to the duty manager immediately.'),
('Service levels','The sample service availability target is 99.5 percent per calendar month, excluding scheduled maintenance documented in advance.'),
('Quality assurance','Every release requires peer review, automated regression checks and documented acceptance criteria before deployment.'),
('Change management','Production changes require a ticket, risk assessment, rollback plan and reviewer approval. Emergency changes are reviewed afterward.'),
('Code review','Each code change needs at least one independent reviewer. Resolve blocking comments and run tests before merging.'),
('Version control','Use descriptive branch names and concise commit messages. Protect the main branch and avoid committing credentials.'),
('Data retention','Routine internal project records are retained for 2 years in this fictional policy. Legal holds override routine deletion schedules.'),
('Privacy requests','Forward data access or deletion requests to the privacy coordinator within 2 business days. Verify identity before releasing records.'),
('Vendor assessment','New vendors undergo security and financial checks before contract signing. Review critical vendors annually.'),
('Conflicts of interest','Disclose potential conflicts to the ethics coordinator before participating in a related purchasing or hiring decision.'),
('Gifts policy','Employees may accept modest promotional gifts below INR 1,000 if no decision is influenced. Higher-value gifts require disclosure.'),
('Accessibility','Digital content should include descriptive labels, keyboard navigation and adequate contrast. Test core workflows with assistive technology.'),
('Recycling','Separate paper, recyclable packaging and electronic waste. IT manages secure disposal of devices containing company information.'),
('Energy conservation','Turn off monitors and meeting room equipment after use. Facilities monitors monthly electricity consumption.'),
('Project kickoff','Every project begins with a charter defining scope, owner, stakeholders, milestones and acceptance criteria.'),
('Risk management','Record project risks with likelihood, impact, mitigation and an owner. Review the register during weekly status meetings.'),
('Project reporting','Project leads publish a weekly status report covering milestones, blockers, decisions and next steps.'),
('Documentation','Technical documentation includes setup instructions, examples, dependencies and known limitations. Update it when behavior changes.'),
('Knowledge sharing','Teams organize a monthly knowledge-sharing session. Presenters archive slides and example code in the internal library.'),
('Research ethics','Research participants must give informed consent. Remove direct identifiers from research datasets unless explicitly authorized.'),
('AI usage','Verify AI-generated output before use. Do not send confidential information to unapproved AI services. Disclose assistance when required.'),
('Model evaluation','Evaluate AI applications using representative test questions, accuracy checks and documented failure cases before deployment.'),
('Document indexing','Split long documents into manageable text chunks and preserve the source filename and page number in metadata. Refresh the index when files change.'),
('Information retrieval','Retrieve relevant text before composing answers. Cite the supporting source and acknowledge when the collection lacks evidence.'),
('Business continuity','Department leads maintain a continuity contact list and alternate work arrangements. Review the plan every 6 months.'),
('Feedback process','Employees can submit improvement suggestions through the People Portal. The responsible team acknowledges suggestions within 5 business days.'),
]

def generate(folder):
    folder=Path(folder); folder.mkdir(parents=True,exist_ok=True)
    for n,(title,body) in enumerate(RECORDS,1):
        name=f'{n:02d}_{title.lower().replace(" ","_")}.pdf'
        c=canvas.Canvas(str(folder/name),pagesize=A4)
        c.setTitle(title+' | Fictional Sample Policy'); c.setAuthor('KnowledgePilot educational sample')
        w,h=A4
        c.setFillColor(HexColor('#17354B')); c.rect(0,h-110,w,110,fill=1,stroke=0)
        c.setFillColor(HexColor('#FFFFFF')); c.setFont('Helvetica-Bold',12); c.drawString(42,h-38,'NORTHSTAR LABS  /  FICTIONAL TRAINING CORPUS')
        c.setFont('Helvetica-Bold',24); c.drawString(42,h-78,title)
        c.setFillColor(HexColor('#536579')); c.setFont('Helvetica',11); c.drawString(42,h-145,f'Sample document {n:02d}  |  Version 1.0  |  Educational use only')
        t=c.beginText(42,h-190); t.setFont('Helvetica',13); t.setFillColor(HexColor('#203040')); t.setLeading(21)
        for line in wrap(body,76): t.textLine(line)
        c.drawText(t)
        c.setFont('Helvetica',10); c.setFillColor(HexColor('#536579')); c.drawString(42,45,'Synthetic example - not an actual employer policy.'); c.drawRightString(w-42,45,'1 / 1')
        c.save()
    return len(RECORDS)

if __name__=='__main__': print(f'Generated {generate(Path(__file__).parent / "sample_pdfs")} sample PDFs.')

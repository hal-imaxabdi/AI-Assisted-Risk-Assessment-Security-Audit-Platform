"""Fill an empty database with sample data for demos: python seed_demo.py"""
from app import app, get_db, OWASP_VULNS, get_risk_level

with app.app_context():
    db = get_db()
    if db.execute('SELECT 1 FROM assets').fetchone():
        raise SystemExit('Assets already exist, nothing changed.')
    db.execute("INSERT INTO organization (name,industry,size,description,contact_email,exposure_level) VALUES (?,?,?,?,?,?)",
               ('Example University', 'Education', 'Large', 'Fictional demo organization', 'it@example.edu', 'High'))
    assets = [('Student Portal', 'Application', 5, 4, 4), ('Library Server', 'Server', 3, 3, 4),
              ('Finance Database', 'Database', 5, 5, 3)]
    for n, (name, kind, c, i, a) in enumerate(assets):
        aid = db.execute("INSERT INTO assets (name,asset_type,description,owner,location,confidentiality,integrity,availability,criticality_score) VALUES (?,?,?,?,?,?,?,?,?)",
                         (name, kind, 'Demo asset', 'IT Department', 'Data Center', c, i, a,
                          round((c + i + a) / 3 * max(c, i, a) / 5, 2))).lastrowid
        for v in OWASP_VULNS[n * 3:n * 3 + 2]:
            score = v['default_likelihood'] * v['default_impact']
            db.execute("INSERT INTO vulnerabilities (asset_id,vuln_code,vuln_name,category,likelihood,impact,risk_score,risk_level,notes) VALUES (?,?,?,?,?,?,?,?,?)",
                       (aid, v['code'], v['name'], v['category'], v['default_likelihood'], v['default_impact'], score, get_risk_level(score), ''))
            db.execute("INSERT INTO generated_checklist (asset_id,vuln_code,vuln_name,checklist_item,nist_ref,status) VALUES (?,?,?,?,?,?)",
                       (aid, v['code'], v['name'], v.get('checklist_item', ''), v.get('nist_control', ''), 'Pending'))
    states = ['Compliant', 'Compliant', 'Partially Compliant', 'Compliant', 'Non Compliant']
    for row in db.execute('SELECT id FROM controls').fetchall()[::2]:
        db.execute("INSERT INTO audit_results (control_id,status,notes) VALUES (?,?,?)",
                   (row['id'], states[row['id'] // 2 % len(states)], 'Demo assessment'))
    db.commit()
    db.close()
print('Demo data added. Open Findings and click "Generate Findings".')

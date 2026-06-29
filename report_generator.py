"""
Report Generator Module
Generates PDF reports of password audits
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT


class ReportGenerator:
    """Generates PDF reports for password audits"""
    
    def __init__(self):
        self.reports_dir = 'reports'
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)
    
    def generate_pdf_report(self, analyses):
        """
        Generate a comprehensive PDF report
        
        Args:
            analyses: List of password analyses
        
        Returns:
            Path to generated PDF
        """
        # Create filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"password_audit_report_{timestamp}.pdf"
        filepath = os.path.join(self.reports_dir, filename)
        
        # Create PDF
        doc = SimpleDocTemplate(filepath, pagesize=letter)
        story = []
        
        # Add title and header
        story.extend(self._create_header())
        story.append(Spacer(1, 0.3 * inch))
        
        # Add summary
        story.extend(self._create_summary(analyses))
        story.append(Spacer(1, 0.2 * inch))
        
        # Add detailed analysis for each password
        for i, analysis in enumerate(analyses, 1):
            if i > 1:
                story.append(PageBreak())
            story.extend(self._create_analysis_section(analysis, i))
            story.append(Spacer(1, 0.2 * inch))
        
        # Add recommendations
        story.append(PageBreak())
        story.extend(self._create_recommendations())
        
        # Add footer
        story.append(Spacer(1, 0.5 * inch))
        story.extend(self._create_footer())
        
        # Build PDF
        doc.build(story)
        
        return filepath
    
    def _create_header(self):
        """Create report header"""
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=6,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        story.append(Paragraph('Personal Password Audit Report', title_style))
        
        # Subtitle
        subtitle_style = ParagraphStyle(
            'Subtitle',
            parent=styles['Normal'],
            fontSize=12,
            textColor=colors.grey,
            alignment=TA_CENTER,
            spaceAfter=6
        )
        story.append(Paragraph('Comprehensive Password Security Analysis', subtitle_style))
        
        # Date
        date_style = ParagraphStyle(
            'Date',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        story.append(Paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y at %H:%M:%S")}', date_style))
        
        return story
    
    def _create_summary(self, analyses):
        """Create summary section"""
        styles = getSampleStyleSheet()
        story = []
        
        heading = ParagraphStyle(
            'SectionHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        )
        story.append(Paragraph('Executive Summary', heading))
        
        # Calculate statistics
        total_passwords = len(analyses)
        breached_count = sum(1 for a in analyses if a.get('breach_detected', False))
        weak_count = sum(1 for a in analyses if a.get('strength', {}).get('score', 0) < 40)
        strong_count = sum(1 for a in analyses if a.get('strength', {}).get('score', 0) >= 70)
        
        # Summary text
        text_style = styles['Normal']
        summary_text = f"""
        This report contains security analysis of {total_passwords} password(s).<br/><br/>
        <b>Key Findings:</b><br/>
        • Total Passwords Analyzed: {total_passwords}<br/>
        • Passwords Found in Breaches: {breached_count}<br/>
        • Weak Passwords: {weak_count}<br/>
        • Strong Passwords: {strong_count}<br/>
        """
        story.append(Paragraph(summary_text, text_style))
        
        return story
    
    def _create_analysis_section(self, analysis, index):
        """Create analysis section for a password"""
        styles = getSampleStyleSheet()
        story = []
        
        # Heading
        heading = ParagraphStyle(
            'AnalysisHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#2d5a96'),
            spaceAfter=10,
            fontName='Helvetica-Bold'
        )
        story.append(Paragraph(f'Password Analysis #{index}', heading))
        
        # Strength Score
        strength = analysis.get('strength', {})
        score = strength.get('score', 0)
        strength_level = strength.get('strength', 'Unknown')
        
        # Color coding for strength
        if score >= 70:
            score_color = colors.green
        elif score >= 40:
            score_color = colors.orange
        else:
            score_color = colors.red
        
        # Score box
        score_table_data = [
            ['Strength Score', f'{score}/100'],
            ['Strength Level', strength_level],
            ['Password Length', f'{analysis.get("password_length", 0)} characters'],
        ]
        
        score_table = Table(score_table_data, colWidths=[2*inch, 2.5*inch])
        score_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f0f8')),
            ('BACKGROUND', (1, 0), (1, -1), score_color if score_color != colors.green else colors.HexColor('#e8f5e9')),
            ('TEXTCOLOR', (1, 0), (1, -1), colors.white if score_color != colors.orange else colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')]),
        ]))
        story.append(score_table)
        story.append(Spacer(1, 0.2 * inch))
        
        # Entropy Information
        entropy = analysis.get('entropy', {})
        entropy_text = f"""
        <b>Entropy Analysis:</b><br/>
        Entropy: {entropy.get('entropy_bits', 0):.2f} bits<br/>
        Entropy Score: {entropy.get('entropy_score', 'Unknown')}<br/>
        Possible Combinations: {entropy.get('possible_combinations', 'N/A')}<br/>
        """
        story.append(Paragraph(entropy_text, styles['Normal']))
        story.append(Spacer(1, 0.1 * inch))
        
        # Breach Detection
        breach_detected = analysis.get('breach_detected', False)
        breach_color = colors.red if breach_detected else colors.green
        breach_status = 'YES - Found in breach' if breach_detected else 'NO - Not found in breaches'
        breach_count = analysis.get('breach_count', 0)
        
        breach_text = f"""
        <b>Breach Detection:</b><br/>
        Breached: <font color="{breach_color.hexval() if hasattr(breach_color, 'hexval') else '#ff0000'}">{breach_status}</font><br/>
        Times Found: {breach_count}<br/>
        Source: Have I Been Pwned API<br/>
        """
        story.append(Paragraph(breach_text, styles['Normal']))
        story.append(Spacer(1, 0.1 * inch))
        
        # Suggestions
        suggestions = analysis.get('suggestions', [])
        if suggestions:
            suggestions_text = '<b>Improvement Suggestions:</b><br/>'
            for i, suggestion in enumerate(suggestions[:5], 1):
                suggestions_text += f"• {suggestion.get('suggestion', 'N/A')}<br/>"
            story.append(Paragraph(suggestions_text, styles['Normal']))
        
        return story
    
    def _create_recommendations(self):
        """Create recommendations section"""
        styles = getSampleStyleSheet()
        story = []
        
        heading = ParagraphStyle(
            'SectionHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        )
        story.append(Paragraph('Security Recommendations', heading))
        
        recommendations = """
        <b>1. Use Strong, Unique Passwords</b><br/>
        Create unique passwords for each online account. Use at least 16 characters with a mix of uppercase, lowercase, numbers, and symbols.<br/><br/>
        
        <b>2. Implement Password Manager</b><br/>
        Use a password manager (Bitwarden, 1Password, LastPass) to securely store and generate complex passwords.<br/><br/>
        
        <b>3. Enable Two-Factor Authentication (2FA)</b><br/>
        Add an extra layer of security by enabling 2FA on critical accounts (email, banking, social media).<br/><br/>
        
        <b>4. Monitor for Breaches</b><br/>
        Regularly check if your passwords appear in data breaches using haveibeenpwned.com.<br/><br/>
        
        <b>5. Update Compromised Passwords Immediately</b><br/>
        If your password appears in this report as breached, change it immediately on the affected service.<br/><br/>
        
        <b>6. Use Passphrases When Possible</b><br/>
        Consider using passphrases (e.g., "Coffee-Dawn-Mountain-42!") which are easier to remember and very secure.<br/><br/>
        
        <b>7. Avoid Common Patterns</b><br/>
        Don't use dictionary words, keyboard patterns (qwerty), personal information (birth dates, names), or simple substitutions (a→@).<br/><br/>
        
        <b>8. Regular Security Audits</b><br/>
        Periodically audit your passwords using this tool to identify weak or compromised passwords.
        """
        
        story.append(Paragraph(recommendations, styles['Normal']))
        
        return story
    
    def _create_footer(self):
        """Create report footer"""
        styles = getSampleStyleSheet()
        story = []
        
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        
        footer_text = """
        <i>This report was generated by Personal Password Auditor.<br/>
        Keep this report confidential and store it securely.<br/>
        For more information, visit: https://github.com/yourrepo/password-auditor</i>
        """
        
        story.append(Paragraph(footer_text, footer_style))
        
        return story
    
    def generate_csv_report(self, analyses):
        """
        Generate a CSV report
        
        Args:
            analyses: List of password analyses
        
        Returns:
            Path to generated CSV
        """
        import csv
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"password_audit_report_{timestamp}.csv"
        filepath = os.path.join(self.reports_dir, filename)
        
        with open(filepath, 'w', newline='') as csvfile:
            fieldnames = [
                'Password Index',
                'Length',
                'Strength Score',
                'Strength Level',
                'Entropy Bits',
                'Breached',
                'Breach Count',
                'Character Types',
                'Timestamp'
            ]
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for i, analysis in enumerate(analyses, 1):
                strength = analysis.get('strength', {})
                entropy = analysis.get('entropy', {})
                char_types = analysis.get('strength', {}).get('character_types', {})
                
                writer.writerow({
                    'Password Index': i,
                    'Length': analysis.get('password_length', 0),
                    'Strength Score': strength.get('score', 0),
                    'Strength Level': strength.get('strength', 'Unknown'),
                    'Entropy Bits': entropy.get('entropy_bits', 0),
                    'Breached': 'Yes' if analysis.get('breach_detected', False) else 'No',
                    'Breach Count': analysis.get('breach_count', 0),
                    'Character Types': ', '.join([k for k, v in char_types.items() if v]),
                    'Timestamp': analysis.get('timestamp', '')
                })
        
        return filepath

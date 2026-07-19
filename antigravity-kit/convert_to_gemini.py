import os
import shutil
import re

def create_dir_if_not_exists(path):
    if not os.path.exists(path):
        os.makedirs(path)

def optimize_agent_frontmatter(content):
    # Split content by the first two '---' to get frontmatter and body
    parts = re.split(r'^---$', content, maxsplit=2, flags=re.MULTILINE)
    if len(parts) < 3:
        return content  # No valid frontmatter
    
    frontmatter = parts[1]
    body = parts[2]
    
    # Parse lines of frontmatter
    lines = frontmatter.strip().split('\n')
    new_lines = []
    for line in lines:
        if line.strip().startswith('skills:'):
            continue  # Remove skills key
        if line.strip().startswith('tools:'):
            continue  # Remove tools key so it inherits all tools natively
        new_lines.append(line)
        
    new_frontmatter = '\n'.join(new_lines)
    
    # Combine back
    optimized_content = f"---\n{new_frontmatter}\n---\n{body}"
    return optimized_content

def replace_references(content):
    # Replace references to Claude Code, Claude, and related terms
    content = re.sub(r'Claude Code\'s native Agent Tool', 'Gemini CLI\'s native Subagent delegation', content, flags=re.IGNORECASE)
    content = re.sub(r'Claude Code\'s native Agent', 'Gemini CLI\'s native Subagent', content, flags=re.IGNORECASE)
    content = re.sub(r'Claude Code', 'Gemini CLI', content, flags=re.IGNORECASE)
    content = re.sub(r'Claude\'s', 'Gemini\'s', content, flags=re.IGNORECASE)
    content = re.sub(r'\bClaude\b', 'Gemini', content, flags=re.IGNORECASE)
    return content

def convert_agents():
    src_dir = os.path.join('.agents', 'agent')
    dest_dir = os.path.join('.gemini', 'agents')
    create_dir_if_not_exists(dest_dir)
    
    print("Converting specialist agents...")
    for filename in os.listdir(src_dir):
        if filename.endswith('.md'):
            src_path = os.path.join(src_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            
            with open(src_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Optimize frontmatter
            content = optimize_agent_frontmatter(content)
            # Replace brand references
            content = replace_references(content)
            
            with open(dest_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  Converted {filename}")

def convert_skills():
    src_dir = os.path.join('.agents', 'skills')
    dest_dir = os.path.join('.gemini', 'skills')
    
    # Remove existing skills folder in .gemini to avoid stale files
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)
        
    print("Copying and optimizing skills...")
    # Copy directory structure
    shutil.copytree(src_dir, dest_dir)
    
    # Walk through copied skills to replace references in SKILL.md and other files
    for root, dirs, files in os.walk(dest_dir):
        for filename in files:
            if filename.endswith('.md') or filename.endswith('.txt'):
                file_path = os.path.join(root, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    optimized_content = replace_references(content)
                    
                    if optimized_content != content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(optimized_content)
                        # print(f"  Optimized brand refs in: {os.path.relpath(file_path, dest_dir)}")
                except Exception as e:
                    print(f"  Error processing {file_path}: {e}")

if __name__ == '__main__':
    convert_agents()
    convert_skills()
    print("\nConversion complete! Local .gemini directory is fully set up and ready to use.")

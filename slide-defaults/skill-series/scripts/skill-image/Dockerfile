# The first series' image, plus the PowerPoint skill and the programs its guide expects.
# Everything already in it stays exactly the same version.
FROM experiment:1
USER root
COPY outer-ca.crt /tmp/outer-ca.crt
ARG HTTPS_PROXY
RUN pip install -q --no-cache-dir --break-system-packages --cert /tmp/outer-ca.crt defusedxml==0.7.1 \
 && export NODE_EXTRA_CA_CERTS=/tmp/outer-ca.crt \
 && npm install -g --silent react-icons@5.7.0 react@19.3.1 react-dom@19.3.1 sharp@0.35.6 \
 && rm -rf /tmp/* /root/.npm /root/.cache
# The skill belongs to root, so the agent can read and run it but not change it.
# The guide calls Python "python".
RUN ln -s /usr/bin/python3 /usr/local/bin/python
RUN install -d -o agent -g agent /home/agent/.claude && install -d /home/agent/.claude/skills
COPY pptx /home/agent/.claude/skills/pptx
RUN chmod -R a+rX,go-w /home/agent/.claude/skills
USER agent

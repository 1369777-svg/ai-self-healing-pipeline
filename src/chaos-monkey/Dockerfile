FROM alpine:latest

RUN apk add --no-cache curl bash

COPY chaos.sh /chaos.sh
RUN chmod +x /chaos.sh

CMD ["/chaos.sh"]

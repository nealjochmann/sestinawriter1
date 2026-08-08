from flask import send_file
import os


def writeStanzaToFile(stanza, file):
	for l in stanza:
		file.write(l+'\n')

def composeEnvoiLines(envoi):
	envoiLines = [];
	for i in [0,2,4]:
		envoiLine = envoi[i]+" "+envoi[i+1]
		envoiLines.append(envoiLine)
	return envoiLines

def writeEnvoiToFile(envoi, file):
	envoiLines = composeEnvoiLines(envoi)
	writeStanzaToFile(envoiLines, file)

def sendSestinaFile(file_to_be_sent):
	return send_file(file_to_be_sent, mimetype="text/plain", download_name="sestina.txt", as_attachment=True)

def writeSestinaToFile(sestina):
	# get filename for temp file
	sestinaFilename = "sestinas/sestina{}.txt"
	counter = 0
	while os.path.isfile(sestinaFilename.format(counter)):
		counter += 1
	sestinaFilename = sestinaFilename.format(counter)

	# write sestina to temp file
	with open(sestinaFilename, "w") as sf:
		for s in sestina[0:6]:
			writeStanzaToFile(s, sf)
			sf.write('\n')
		writeEnvoiToFile(sestina[6], sf)
		sf.close()

	# download the temp file
	sendSestinaFile(sestinaFilename)

	#TODO: cleanup

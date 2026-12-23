"""data.py : the plain lines of the A13 combined issue sheet. (ID, line, effect)"""
G=[
("G1","What a kill means, and how a stored kill ends","Q-02",[
("KE-01","The texts say that a hard kill blocks every order, exits included. The code blocks new entries only, as a soft kill does; no exit asks the kill switch before it is sent.","During a hard kill the square-offs, the emergency exits and the reconciler can send orders beside the kill's own closing run."),
("KE-02","The function that ends a kill is described as \"Manual operator action only\", but it accepts any caller, both kinds of kill, any cause, and also a closing run that is still working.","A hard kill can end without an operator, and a kill can end while its closing run still works."),
("KE-03","Only one cause of a kill is stored. A second cause leaves at most a log line, and one clear ends both.","On an ordinary day the 15:15 kill is stored first; a later cause that raises only a soft kill is then not stored, and the stored reason does not tell you of it."),
("RV-01","Every kill of an earlier day, a hard kill included, is cleared by the next start without an operator. This follows your recorded decision of 20-Jun-2026, but the analysis of the cleared kills that was to replace the block was never built, and some causes do not come back by themselves.","After a hard kill the system trades again on the next day although nobody has looked at the cause. The old notes record two clears of this kind: 17-Jul-2026 (a pause set by the operator the day before) and 10-Sep-2026 (an emergency kill of the day before)."),
("RV-02","On the same day, a start clears a scheduled kill (for example the 15:15 one) after looking only at the first stored cause and at three trade statuses. An emergency soft kill raised after it, or a position whose entry or exit is still on its way, does not stop the clear.","A start that should halt does not. After 15:15 no entry follows, because the entry window is over; inside a daily-loss stop earlier in the day entries can start again (RV-13)."),
("BK-03","The evening check sets a soft kill \"for tomorrow\", but the next start clears it; on an ordinary day nothing is stored at all, because the 15:15 kill is still active. The check's report says that a kill was triggered and must be cleared by hand.","A violation found in the evening stops nothing on the next day, and the message says something else."),
]),
("G2","Storing and reading a kill",None,[
("KE-05","If a hard kill cannot be written to the database, the state does not change and the closing run does not start.","Positions stay open; new entries stay allowed too, unless a soft kill was already active."),
("KE-06","A stored kill that cannot be read at a start counts as \"no kill\". One whose time cannot be read is never cleared by its date.","The system could trade although a kill is stored; in the second case the starts halt until an operator clears it (a scheduled soft kill without an open trade apart)."),
("BK-08","When a kill cannot be stored, most of the parts that raised it neither try again nor tell the operator, and one tells the operator that the kill was made.","Entries go on, or an unprotected position stays, and you are not told, or are told that the system has stopped."),
("RV-11","The parts that read the stored kill do not agree on what an unreadable one means: the start, the clear script and the metrics take it for \"no kill\"; the others report \"unknown\", \"not ok\" or a warning.","The one reader whose answer decides about trading, the start, reads it as \"no kill\"."),
("RV-12","The documented steps to restore the database, and the new empty database of the recovery guide, replace or remove a stored kill, and no text says so.","After such a restore on the day of a hard kill, trading can start again without a clear or a record."),
]),
("G3","The closing run of a hard kill: does it really close everything",None,[
("KE-07","A hard kill neither cancels nor marks an entry order that is still working at the broker, although the sources say that it cancels the open orders. A stop or target that cannot be cancelled gives no alert.","A new position can arise after a hard kill."),
("KE-08","If the system's own open trades cannot be read, the whole closing run ends; if the broker's positions cannot be read, its last step, the sweep, ends. Neither is repeated, and after a failed sweep the log can still say that all positions are flat.","Positions stay open under a hard kill with a log line only."),
("KE-09","Three texts say that a closing run also covers positions that appear while it works. The code never looks for new positions again; a run can last up to two hours.","An intraday position that appears in that time can stay open under a hard kill."),
("KE-10","The closing run takes the broker's acceptance of an exit order for the exit itself: it removes the stop and the target first, does not follow the order until it fills, and reports the position as flat.","If the exit does not fill, a live position has no protection and is reported as flat."),
("KE-11","The closing run sends its exit without looking for another closing order that is still open for the same position.","If both orders fill, the position is reversed. The old notes record one such case, on 19-Jun-2026; two guards were added after it, and this finding is what they leave open."),
("KE-12","A trade whose filled quantity is not recorded yet is skipped, and its symbol is then left out of the sweep as well.","A position of that symbol stays open under a hard kill and no line says so. The state lasts for one step of each new order, or longer after a failed write."),
("KE-13","An empty or missing position list is read as \"flat\": the run then sends no exit and marks the trade as closing, although its stop and target are already cancelled.","If such an answer came, an open position would be left without protection."),
("KE-16","Without a last price the closing run sends a market order without a protection band. The broker's published rule says that such an order is refused; the run then tries again, with a new price read each time, for up to two hours.","An emergency exit can be refused after the stop and the target are already gone."),
]),
("G4","Delivery and other products at a hard kill",None,[
("KE-15","A position under the product NRML would be \"closed\" with a delivery order, which does not offset it. The log line names the intraday fallback, and the message says only that the position is being closed.","The position would stay open, with a delivery sale beside it. No order of this system uses the product."),
("KE-21","A hard kill leaves delivery positions open, by your recorded decision of 30-Jul-2026. The same decision asks for a check that such a position has a live stop trigger at the broker, and for a CRITICAL if not; this was not built.","A delivery position without protection can stay open under a hard kill, while the log says only that it was spared."),
("KE-22","The code that would recover an interrupted entry would answer a filled delivery entry under a hard kill with an intraday sale. The old system does not connect this code.","Where it ran, the intraday sale would stand beside the delivery position and leave that position open."),
]),
("G5","What raises a kill, and which kind",None,[
("KE-04","The counter of \"consecutive\" API failures is never set back by a success, so three counted failures (the number in the committed settings) at any time in the life of the process raise the soft kill.","New entries are blocked for the rest of the day."),
("BK-01","When the broker rejects the login session, a hard kill follows if the order monitor is watching an order, and a soft kill otherwise. The hard kill starts a closing run that must use the same rejected session.","By the code, such a closing run changes nothing at the broker and retries for two hours; the same day then needs an operator. The old notes record two kills by failed order checks before the market opened (16 and 18-Jun-2026), by the code of that time."),
("BK-06","Three failed polls in a row raise the hard kill and stop the order monitor for good. The failures are counted across all watched orders; if three orders are being watched, the three failures can occur within one cycle. When the monitor ends, the only parts that would record a late entry fill, protect it or cancel the entry end as well.","An entry that is still working can fill after the monitor stops. The system then does not record that fill, place its stop or target, cancel the entry at its timeout, or poll resting stops; the 15:15 monitor step also does not run in that process. (Two kills in June 2026 in the old notes: see BK-01.)"),
("BK-11","When the connection of the live price feed is lost and does not come back, every new entry stops, although nothing is subscribed to the feed until an exit retry needs a price.","A connection that carries nothing can end the day's entries, and also stop a restart on the same day."),
]),
("G6","The daily-loss stop",None,[
("BK-12","The daily-loss stop adds up the results of both books, intraday and delivery. When the limit is reached, the intraday positions are closed and new entries of both books stop, also when the loss came from delivery. The old notes record your requirement of 06-Aug-2026 that a halt should apply to the affected book only.","Positions are closed and entries stop in a book that made no loss."),
("RV-13","The daily-loss kill is stored last, after the square-off. If the process ends before that, the halt can be lost. The square-off also sets the day's loss back to zero, so after a clear on the same day the loss counts from zero.","Trading can go on after the daily loss limit was reached."),
]),
("G7","The operator's controls: stop and resume","Q-03",[
("BK-04","The running system has no control with which an operator can raise a kill, although a locked decision, the operator documents and a control screen speak of one.","A person cannot make an emergency stop without giving up the management of open positions."),
("RV-14","The only halt that an operator has is to stop the service. It ends the management of open positions, stores no halt, and the next start trades without a question.","Open positions are then not managed, and the runbook's words \"HARD\" and \"NUCLEAR\" for a stop can be taken for the states of the kill switch."),
("RV-03","The two ways in which an operator clears a kill do not ask about the cause, open positions or an unfinished closing run. One of them (`--resume`) clears a hard kill without a second step; the other asks for `--force`.","A hard kill can be lifted while positions are open and its cause still exists."),
("RV-08","The resume script stops the service before it looks at the kill, and reports success whatever the start does.","The stop cuts off a closing run that still works, and if the word `--force` was forgotten the service then stays down; even a trial run can take the service down; and the script can report success while nothing runs."),
]),
("G8","Stops, restarts and halts while positions are open","Q-01",[
("RV-04","A kill that the start itself raises ends in three different ways. In one case the start can fail, begin again ten seconds later and fail again as long as the cause lasts, although the recovery is meant not to loop.","The operator gets three pictures of one state; in the repeating case each repeated run sends a CRITICAL message. The old notes record one start that a kill ended, on 10-Aug-2026."),
("RV-05","A stop leaves no trace of an unfinished closing run except a log line, and in four cases the process or its connection ends without waiting for the run (the old notes record one of them for 10-Aug-2026).","Positions can stay open after a hard kill with a log line as the only sign."),
("RV-06","A closing run that was cut off is never taken up again.","Positions whose stop and target were already cancelled stay without protection until a start gets past the halt and the reconciler places a new stop."),
("RV-07","After an emergency kill, a restart on the same day ends in a halt. Nothing then manages the open positions, and an entry order that still works at the broker can fill without a stop.","Open positions depend on the orders that rest at the broker, on the broker's own square-off for intraday positions, and on you."),
]),
("G9","Telling the operator: messages, records and the alarm","Q-02 (for RV-15)",[
("BK-07","For five of the six causes of a hard kill the trading process sends no message when the kill is raised. Only a position that the closing run cannot close brings a message that names it.","Entries stop and positions are closed; for a kill after 09:14 the first message that is certain to name it comes with the evening report."),
("BK-02","In eight cases the stored reason, the name of the part or the message is wrong or leaves out what an operator needs. Examples: the trade is not named, or the text says \"Closing all positions\" while delivery stays.","Before a clear, an operator has to search the logs for the cause or the trade."),
("KE-17","The ways in which a kill ends leave unequal traces: an automatic clear is stored but publishes no event and sends no message, and an operator's clear leaves no record of the cause that it cleared.","The cleared kill is counted and shown as routine; after the resume script its cause is found in the log files only."),
("KE-18","When several positions without a trade of their own still cannot be closed after two hours, only the first one is reported, because all of them share one alert key.","A CRITICAL message about an open position is lost."),
("KE-20","The closing run writes no order row and no closing reason for its exits, although two texts name it as the writer of that reason. Its closes are later booked as somebody else's.","The records point to an operator or the broker, not to the kill; no order changes."),
("RV-10","The check that raises the alarm when the system is down reads any stored kill as \"parked by operator\" and stays silent.","It gives no alarm after an emergency halt, and none when the service does not start in the morning while the kill of the day before is still stored. Two other messages remain (the watcher's warning and the 09:14 check)."),
("RV-15","The daily report's line \"Kill Switch Events\" counts only the automatic clears and never a raised kill.","The report gives no sign of a hard kill of the day under its own heading for it."),
]),
("G10","What the operator documents say",None,[
("BK-09","The operator documents describe causes and effects of the kills that the code does not have. Examples: that a hard kill closes all positions (delivery stays open), or that a stopped order monitor raises a kill (it does not).","An operator who relies on them can take open delivery positions for closed, or follow an emergency procedure that raises no kill."),
("RV-09","The operator texts give four different ways out of a kill. One does not work, one leaves no trace, and one ends in a paper process.","After a hard kill the documents can lead to a service that does not come up, or to a process that does not trade live."),
]),
("G11","Old texts in the code, fixed limits and one start check",None,[
("KE-14","Ten texts of the kill switch's own code do not describe what the code does.","Texts only; no order, exit, state or alert changes."),
("BK-05","Several limits are written in the code only and have no setting: the closing run's retry times and its two-hour end, the pauses between two alerts, the 15 seconds that a stop waits for the run, and the 30 minutes of the token check.","No effect at the present values."),
("KE-23","The live start's check for a missing kill switch looks at the main program's object, not at the risk engine that is built after it, so the missing connection it names would pass.","None with the committed set-up; five other checks before an order would still refuse an entry."),
]),
]
REC={
"G1":"The future system should say in one place what each kind of kill blocks, who may end it and what must be checked first, and should keep every cause of a kill with its time, so that a clear never hides a second cause. How a kill of an earlier day ends stays your decision; Q-02 asks only what you meant in the old system.",
"G2":"The future system should treat a kill that cannot be stored or read as a kill in force: block entries at once, tell you, and keep trying. All readers should follow one rule, and a restored database must not remove a kill without a record.",
"G3":"When everything must be closed, the future system should also cancel the entries that still work, look at the broker again until nothing is left, count an exit as done only when it has filled, send no second exit while one is open, and never read a failed or empty answer as \"flat\".",
"G4":"The future system should have one rule for each product that says what a hard kill closes and what it leaves, and should check that every position it leaves has live protection at the broker, with an alert to you if not.",
"G5":"The future system should give each cause a stated kind of kill that still can do its work in that situation, count what the counter's name says, not let a stop end the parts that protect open positions, and not stop trading for a part that is not in use.",
"G6":"The future system should state for which book a loss counts and which book stops, store the halt before it starts to close, and keep the day's loss until the day ends. How far the stop reaches is your decision.",
"G7":"The future system should have one written procedure for stop and resume that shows the cause, the open positions and any unfinished exit before anything is cleared, and reports what the start really did. Whether an operator's stop inside the running system is wanted is your decision; Q-03 asks what you wanted in the old one.",
"G8":"The future system should know after any stop or crash, from stored facts, which exits were not finished, and should say for every halt who looks after the open positions and their protection. Q-01 asks what was meant in the old system.",
"G9":"The future system should send one clear message for every kill, every kill that failed and every clear, with the cause, the trade or symbol and what is still open; record its own closes as its own; and keep the alarm for a system that is down independent of an old or automatic kill.",
"G10":"The future system should have one short operator guide that is checked against the running system, with one way out for each kind of halt.",
"G11":"The old texts need no work of their own. The future system should make limits that matter visible as settings, and a start check should test the part that is really used.",
}
# question: records, group, what the old system did
Q={
"Q-01":("RV-07","G8","What the old system did: it ended the start with a halt. Nothing looked after the open positions until an operator cleared the kill, or until the next day's start cleared it."),
"Q-02":("RV-01, RV-15","G1 and G9","What the old system did: it cleared every kill of an earlier day at the next start. The daily report only counts the cleared kills; nothing analyses them."),
"Q-03":("BK-04, RV-14","G7","What the old system did: it had no such control. An operator could only stop the service, which also ends the management of open positions."),
}
KD=[
("KD-1","KE-04","the counter of \"consecutive\" API failures that no success sets back.",
 "The step that sets the counter back was written but never connected. The rule does not call a part that is not connected a known defect.",
 "The counter as it is connected is the mechanism. It ignores every success for certain, so it is a known defect (provisional)."),
("KD-2","KE-09","a closing run that does not see a position that appears while it works.",
 "Such a position is a second event that has to fall into the time of the run (seconds, or up to two hours), so the fault does not show each time the run works, and it is not a known defect.",
 "The three texts name exactly this case, a position that appears while a run works, and the code misses it every time, so it is a known defect (provisional)."),
("KD-3","RV-10","the alarm that stays silent under any stored kill.",
 "The check's own table, its comment and its design note say that it stays silent under an active kill. It does what they say, so it is not a known defect.",
 "Its purpose, its words \"operator ... parked it\" and the operator documents want an alarm when nobody has parked the system, so it is a known defect (provisional)."),
]
U={
"KE-19":"whether a kill, a clear by an operator, a failed write or an unfilled order of a closing run ever happened in live use. The old notes name several kills and clears of June to August 2026, but they do not all agree.",
"BK-10":"which causes ever raised a kill, and whether the counter of KE-04 ever reached three without an outage. The old notes name causes for some days of June to September 2026.",
"RV-16":"whether a start ever ended in a halt, whether a hard kill was ever cleared and by which way, what was installed, which settings were in force, and whether the watcher can start the service inside the resume script.",
}

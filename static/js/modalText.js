
const onClickInsertButton = () => {
    updateConfirmText();
};


const updateConfirmText = () => {
// create div tag
    const confirmDiv =  document.createElement('div');
    const divId = "confirm-div";
    confirmDiv.setAttribute("id",divId);
// Remove previous div tag
    deleteContent(divId);
// get selected machine Item
    const selectedMachineData = document.getElementById("machine").value;
    const machineNameText = document.createElement('h5');
    machineNameText.innerText  = "Machine: "+selectedMachineData;

// get tool correction data text
    const toolCorrectionAmountText = createCorrectionAmountDataText();
// Adding text to a div tag
    confirmDiv.appendChild(machineNameText);
    confirmDiv.appendChild(toolCorrectionAmountText);
// add a div to modal
    document.getElementById("confirm-content").appendChild(confirmDiv);
}

const createCorrectionAmountDataText = () => {
    const correctionAmountDiv =  document.createElement('div');

    const correctionAmountDiv1 =  document.createElement('div');
    correctionAmountDiv1.classList.add("border-top","border-secondary","border-6");

    const offsetLabel = document.createElement("h4");
    offsetLabel.innerText = 'Offset'
    correctionAmountDiv1.appendChild(offsetLabel);

    if (Number(document.getElementById("id_top_offset").value)){
        const taper_top_system = document.createElement("h5");
        taper_top_system.innerText = `Taper Top =${document.getElementById("id_top_offset").value}`;

        correctionAmountDiv1.appendChild(taper_top_system);
    }
    if (Number(document.getElementById("id_bottom_offset").value)){
        const taper_bottom_system = document.createElement("h5");
        taper_bottom_system.innerText = `Taper Bottom =${document.getElementById("id_bottom_offset").value}`;
        correctionAmountDiv1.appendChild(taper_bottom_system);
    }
    if (Number(document.getElementById("id_deviate_offset").value)){
        const deviate_system = document.createElement("h5");
        deviate_system.innerText = `Deviate =${document.getElementById("id_deviate_offset").value}`;
        correctionAmountDiv1.appendChild(deviate_system);
    }

    // เพิ่มบรรทัดขีดเส้นแล้วตามด้วยคำว่า "Angle"
    const angleLabel = document.createElement("h4");
    angleLabel.classList.add("border-top", "border-secondary", "border-6");
    angleLabel.innerText = 'Angle';
    correctionAmountDiv1.appendChild(angleLabel);

    if (Number(document.getElementById("id_angle_r_offset").value)){
        const side_r_macro = document.createElement("h5");
        side_r_macro.innerText = `Angle System 2 (Angle Top) =${document.getElementById("id_angle_r_offset").value}`;
        correctionAmountDiv1.appendChild(side_r_macro);
    }
    if (Number(document.getElementById("id_angle_l_offset").value)){
        const side_l_macro = document.createElement("h5");
        side_l_macro.innerText = `Angle System 1 (Angle Button) =${document.getElementById("id_angle_l_offset").value}`;
        correctionAmountDiv1.appendChild(side_l_macro);
    }

    
    

    const stop_machine_flg = document.getElementById("id_stop_machine").checked;
    let stop_machine_status = "";
    if (stop_machine_flg){
        stop_machine_status = "Stop Machine: Yes";
    }else{
        stop_machine_status = "Stop Machine: No";
    }
    const stop_machine = document.createElement("h5");
    stop_machine.classList.add("border-top", "border-secondary", "border-6");
    stop_machine.innerText = stop_machine_status;
    correctionAmountDiv1.appendChild(stop_machine);

    correctionAmountDiv.appendChild(correctionAmountDiv1);

    return correctionAmountDiv;
    }

    // delete content function
    const deleteContent = (targetId) => {
    if (document.getElementById(targetId) != null){
        const targetContent = document.getElementById(targetId);
        targetContent.remove();
    }
}
 // It works when you click insert button
document.getElementById("insert-button").addEventListener("click", () => onClickInsertButton());

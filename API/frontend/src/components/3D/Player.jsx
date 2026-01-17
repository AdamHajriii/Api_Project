import React, { useRef, useState, useEffect } from 'react';
import { useFrame, useThree } from '@react-three/fiber';
import { useGLTF, useAnimations, useKeyboardControls } from '@react-three/drei';
import * as THREE from 'three';

const Player = ({ setInterfaceState, isInterfaceOpen }) => {
    const { scene, animations } = useGLTF('/charachter.glb');
    const group = useRef();
    const { actions, names } = useAnimations(animations, group);
    const [, getKeys] = useKeyboardControls();
    const { camera, gl } = useThree();

    // State for movement
    const [currentAction, setCurrentAction] = useState('Idle');

    // Mouse Look State
    const yaw = useRef(0); // Rotated 180 degrees from Math.PI
    const pitch = useRef(0.2); // Slight look down

    useEffect(() => {
        // Lock pointer on click
        const handleClick = () => {
            if (!isInterfaceOpen && !document.pointerLockElement) {
                try {
                    const promise = gl.domElement.requestPointerLock();
                    if (promise && promise.catch) {
                        promise.catch(err => {
                            if (err.name !== 'NotAllowedError' && err.name !== 'SecurityError') {
                                console.warn('Pointer lock failed:', err);
                            }
                        });
                    }
                } catch (err) {
                    console.warn('Pointer lock request error:', err);
                }
            }
        };

        const handleMouseMove = (e) => {
            if (document.pointerLockElement === gl.domElement && !isInterfaceOpen) {
                yaw.current -= e.movementX * 0.002;
                pitch.current -= e.movementY * 0.002;

                // Clamp pitch
                pitch.current = Math.max(-0.5, Math.min(1.0, pitch.current));
            }
        };

        document.addEventListener('click', handleClick);
        document.addEventListener('mousemove', handleMouseMove);

        return () => {
            document.removeEventListener('click', handleClick);
            document.removeEventListener('mousemove', handleMouseMove);
        };
    }, [gl, isInterfaceOpen]);

    useEffect(() => {
        if (isInterfaceOpen) {
            document.exitPointerLock();
        }
    }, [isInterfaceOpen]);

    useEffect(() => {
        if (names.length > 0 && !names.includes('Idle')) {
            setCurrentAction(names[0]);
        }
    }, [names]);

    useEffect(() => {
        if (actions[currentAction]) {
            actions[currentAction].reset().fadeIn(0.2).play();
            return () => actions[currentAction]?.fadeOut(0.2);
        }
    }, [currentAction, actions]);

    useFrame((state, delta) => {
        if (isInterfaceOpen) {
            if (currentAction !== 'Idle' && actions['Idle']) setCurrentAction('Idle');
            return;
        }

        const { forward, backward, left, right, interact } = getKeys();

        // Apply rotation from mouse
        group.current.rotation.y = yaw.current;

        const pos = group.current.position;

        // Interaction Logic
        if (interact) {
            // Blackboard check (Moved front to Z=13, Left X=-2)
            if (pos.z > 8 && Math.abs(pos.x + 2) < 5) {
                setInterfaceState('blackboard');
            }
            // Bag check
            else if (Math.abs(pos.x) < 2 && pos.z > 0 && pos.z < 4) {
                setInterfaceState('desk');
            }
        }

        // Movement Logic (Relative to Camera/Character Facing)
        const moveSpeed = 5 * delta;
        const moveVector = new THREE.Vector3(0, 0, 0);

        if (forward) moveVector.z -= 1;
        if (backward) moveVector.z += 1;
        if (left) moveVector.x += 1;
        if (right) moveVector.x -= 1;

        if (moveVector.length() > 0) {
            moveVector.normalize().multiplyScalar(moveSpeed);
            // Rotate vector by character rotation (yaw)
            moveVector.applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw.current);

            group.current.position.add(moveVector);

            // Animation
            const walkAnim = names.find(n => n.toLowerCase().includes('walk')) || names[1] || names[0];
            if (currentAction !== walkAnim) setCurrentAction(walkAnim);
        } else {
            const idleAnim = names.find(n => n.toLowerCase().includes('idle')) || names[0];
            if (currentAction !== idleAnim) setCurrentAction(idleAnim);
        }

        // Camera Follow (TPS with Orbit)
        const camDist = 5;
        const camHeight = 3;

        // Calculate offset based onYaw and Pitch
        const offset = new THREE.Vector3(0, 0, camDist);
        offset.applyAxisAngle(new THREE.Vector3(1, 0, 0), pitch.current);
        offset.applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw.current);

        const targetPos = pos.clone().add(new THREE.Vector3(0, camHeight, 0)).add(offset);

        state.camera.position.lerp(targetPos, 0.2); // Snappy follow
        state.camera.lookAt(pos.clone().add(new THREE.Vector3(0, 2, 0)));
    });

    return (
        <group ref={group} position={[0, 5, 0]} dispose={null}>
            <primitive object={scene} scale={[0.8, 0.8, 0.8]} />
        </group>
    );
};

export default Player;

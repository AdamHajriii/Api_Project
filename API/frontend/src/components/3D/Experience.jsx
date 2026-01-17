import React, { Suspense } from 'react';
import { useGLTF, Environment, Text } from '@react-three/drei';
import Player from './Player';
import CardSystem from './CardSystem';

const ClassroomEnvironment = () => {
    const { scene } = useGLTF('/environmentfinal.glb');
    return <primitive object={scene} />;
};

const Experience = ({ setInterfaceState, isInterfaceOpen, brightness = 1.0, cardsUnlocked, onUnlock }) => {
    return (
        <>
            <ambientLight intensity={0.5 * brightness} />
            <directionalLight position={[10, 10, 5]} intensity={1 * brightness} castShadow />

            <Suspense fallback={null}>
                <ClassroomEnvironment />
                {!cardsUnlocked && <CardSystem onUnlock={onUnlock} />}
                <Player setInterfaceState={setInterfaceState} isInterfaceOpen={isInterfaceOpen} />
            </Suspense>

            {/* Floating Labels to key locations */}
            <Text
                position={[-2, 7.5, 13]} // Left 2, Front 3 (16 -> 13)
                fontSize={0.5}
                color={cardsUnlocked ? "white" : "#666"}
                anchorX="center"
                anchorY="middle"
                outlineWidth={0.02}
                outlineColor="black"
            >
                Office Archive {cardsUnlocked ? "(Press E)" : "(Locked)"}
            </Text>

            <Text
                position={[0, 7, 2]} // Up 1 unit (6 -> 7)
                rotation={[0, -Math.PI / 2, 0]}
                fontSize={0.4}
                color={cardsUnlocked ? "white" : "#666"}
                anchorX="center"
                anchorY="middle"
                outlineWidth={0.02}
                outlineColor="black"
            >
                My Bag {cardsUnlocked ? "(Press E)" : "(Locked)"}
            </Text>

            {!cardsUnlocked && (
                <Text
                    position={[0, 8, -9]}
                    fontSize={0.4}
                    color="#646cff"
                    outlineWidth={0.02}
                    outlineColor="black"
                >
                    Unlock Features: Click Cards in Sequence
                </Text>
            )}
        </>
    );
};

export default Experience;

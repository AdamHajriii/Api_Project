import React, { useRef, useState, useEffect } from 'react';
import { useFrame } from '@react-three/fiber';
import { Text, Float, Html } from '@react-three/drei';
import * as THREE from 'three';

const Card = ({ id, label, position, onClick, isSelected, isCorrect, isWrong, order }) => {
    const mesh = useRef();
    const [hovered, setHovered] = useState(false);
    const [flipped, setFlipped] = useState(false);

    // Animation values
    const targetRotationY = flipped ? Math.PI : 0;
    const targetScale = hovered ? 1.1 : 1;
    const targetJump = hovered ? 0.2 : 0;
    const [shake, setShake] = useState(0);

    useEffect(() => {
        if (isWrong) {
            setShake(1);
            const timer = setTimeout(() => setShake(0), 500);
            return () => clearTimeout(timer);
        }
    }, [isWrong]);

    useFrame((state, delta) => {
        if (!mesh.current) return;

        // Smoothly rotate
        mesh.current.rotation.y = THREE.MathUtils.lerp(mesh.current.rotation.y, targetRotationY, 0.1);

        // Smoothly scale
        const s = THREE.MathUtils.lerp(mesh.current.scale.x, targetScale, 0.1);
        mesh.current.scale.set(s, s, s);

        // Shake if wrong
        const shakeX = shake ? Math.sin(state.clock.elapsedTime * 40) * 0.1 : 0;

        // Subtle hover float
        mesh.current.position.y = position[1] + targetJump + Math.sin(state.clock.elapsedTime * 2) * 0.05;
        mesh.current.position.x = position[0] + shakeX;
    });

    const handleClick = () => {
        setFlipped(!flipped);
        onClick(id);
    };

    return (
        <group position={position}>
            <mesh
                ref={mesh}
                onPointerOver={() => setHovered(true)}
                onPointerOut={() => setHovered(false)}
                onClick={handleClick}
                castShadow
            >
                <boxGeometry args={[0.6, 0.9, 0.05]} />
                <meshStandardMaterial
                    color={isWrong ? '#ff4444' : (isCorrect ? '#44ff44' : (isSelected ? '#646cff' : '#ffffff'))}
                    emissive={isWrong ? '#ff0000' : (isCorrect ? '#00ff00' : '#000000')}
                    emissiveIntensity={hovered ? 0.5 : 0.2}
                />

                {/* Front Side Label */}
                <Text
                    position={[0, 0, 0.03]}
                    fontSize={0.3}
                    color="black"
                    anchorX="center"
                    anchorY="middle"
                >
                    ?
                </Text>

                {/* Back Side Label (revealed when flipped) */}
                <Text
                    position={[0, 0, -0.03]}
                    rotation={[0, Math.PI, 0]}
                    fontSize={0.3}
                    color="black"
                    anchorX="center"
                    anchorY="middle"
                >
                    {label}
                </Text>
            </mesh>

            {isSelected && order && (
                <Text
                    position={[0, 0.6, 0]}
                    fontSize={0.2}
                    color="#646cff"
                >
                    {order}
                </Text>
            )}
        </group>
    );
};

export default Card;

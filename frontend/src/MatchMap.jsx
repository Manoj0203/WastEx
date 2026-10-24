import React, { useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Polyline, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Hackathon Fail-Safe: Use HTML/CSS divIcons to guarantee they load without external image links!
const createCustomIcon = (color) => {
  return L.divIcon({
    className: 'custom-marker',
    html: `<div style="background-color: ${color}; width: 24px; height: 24px; border-radius: 50%; border: 3px solid white; box-shadow: 0 2px 5px rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center;"><div style="width: 8px; height: 8px; background: white; border-radius: 50%;"></div></div>`,
    iconSize: [24, 24],
    iconAnchor: [12, 12]
  });
};

const sellerIcon = createCustomIcon('#ef4444'); // Red
const buyerIcon = createCustomIcon('#10b981'); // Green

const CITY_COORDINATES = {
  'madurai': [9.9252, 78.1198],
  'coimbatore': [11.0168, 76.9558],
  'bangalore': [12.9716, 77.5946],
  'chennai': [13.0827, 80.2707],
  'salem': [11.6643, 78.1460],
  'trichy': [10.7905, 78.7047],
  'tiruchirappalli': [10.7905, 78.7047],
  'erode': [11.3410, 77.7172],
  'tiruppur': [11.1085, 77.3411],
  'vellore': [12.9165, 79.1325],
  'thoothukudi': [8.7642, 78.1348],
  'vijayawada': [16.5062, 80.6480],
  'hyderabad': [17.3850, 78.4867],
  'jaggayyapeta': [16.8920, 80.0976],
  'maharashtra': [19.7515, 75.7139],
  'karnataka': [15.3173, 75.7139],
  'tamil nadu': [11.1271, 78.6569],
};

const getCoordinates = async (locationStr) => {
  if (!locationStr || locationStr === "—") return null;
  
  const city = locationStr.split(',')[0].trim().toLowerCase();
  
  if (CITY_COORDINATES[city]) {
    return CITY_COORDINATES[city];
  }

  try {
    const response = await fetch(`https://nominatim.openstreetmap.org/search?q=${encodeURIComponent(locationStr)}&format=json&limit=1`);
    const data = await response.json();
    if (data && data.length > 0) {
      return [parseFloat(data[0].lat), parseFloat(data[0].lon)];
    }
  } catch (error) {
    console.error("Nominatim API error:", error);
  }
  
  return null;
};

const MapController = ({ sellerCoords, buyerCoords, isExpanded, recenterTrigger }) => {
  const map = useMap();

  useEffect(() => {
    // Fix for Leaflet grey tiles (empty space) issue when resizing
    // The CSS transition takes 300ms. We wait 400ms to ensure it is completely finished 
    // before telling Leaflet to recalculate its dimensions and fetch missing tiles.
    const timeout = setTimeout(() => {
      map.invalidateSize(true);
      if (sellerCoords && buyerCoords) {
        const bounds = L.latLngBounds([sellerCoords, buyerCoords]);
        map.flyToBounds(bounds, { padding: [50, 50], duration: 1.5 });
      } else if (sellerCoords) {
        map.flyTo(sellerCoords, 10, { duration: 1.5 });
      }
    }, 400);
    
    return () => clearTimeout(timeout);
  }, [map, sellerCoords, buyerCoords, isExpanded, recenterTrigger]);

  return null;
};

const MatchMap = ({ sellerLocation, activeBuyerLocation }) => {
  const [sellerCoords, setSellerCoords] = React.useState(null);
  const [buyerCoords, setBuyerCoords] = React.useState(null);
  const [isExpanded, setIsExpanded] = React.useState(false);
  const [recenterTrigger, setRecenterTrigger] = React.useState(0);

  useEffect(() => {
    let isActive = true;
    const fetchCoords = async () => {
      let sCoords = await getCoordinates(sellerLocation);
      let bCoords = null;
      
      if (activeBuyerLocation) {
        bCoords = await getCoordinates(activeBuyerLocation);
      }

      // Fix for overlapping markers: if Seller and Buyer are in the exact same city,
      // we offset the Buyer slightly so both pins are clearly visible for the demo!
      if (sCoords && bCoords && sCoords[0] === bCoords[0] && sCoords[1] === bCoords[1]) {
        // Offset by roughly 10-15km to simulate local transport. 
        // We use negative values (-0.05) to push the pin South-West (inland) 
        // instead of North-East (+0.05) which pushes coastal cities like Chennai into the ocean!
        bCoords = [bCoords[0] - 0.05, bCoords[1] - 0.05]; 
      }

      if (isActive) {
        setSellerCoords(sCoords);
        setBuyerCoords(bCoords);
      }
    };
    fetchCoords();
    return () => { isActive = false; };
  }, [sellerLocation, activeBuyerLocation]);

  const defaultCenter = [20.5937, 78.9629]; 
  const center = sellerCoords || defaultCenter;

  const btnStyle = {
    background: 'var(--primary-light, #ecfdf5)', 
    border: '1px solid var(--primary, #10b981)', 
    borderRadius: '8px',
    cursor: 'pointer', 
    fontSize: '16px', 
    color: 'var(--primary, #10b981)', 
    width: '32px',
    height: '32px',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    transition: 'background 0.2s'
  };

  return (
    <div style={{ height: isExpanded ? '400px' : 'auto', position: 'relative' }}>
      {/* Dimmed Background Overlay when expanded */}
      {isExpanded && (
        <div 
          onClick={() => setIsExpanded(false)}
          style={{ position: 'fixed', inset: 0, backgroundColor: 'rgba(0,0,0,0.6)', zIndex: 999 }} 
        />
      )}

      <div 
        className="card" 
        style={isExpanded 
          ? { position: 'fixed', top: '5vh', left: '5vw', width: '90vw', height: '90vh', zIndex: 1000, display: 'flex', flexDirection: 'column', padding: '20px', boxShadow: '0 20px 50px rgba(0,0,0,0.5)', transition: 'all 0.3s ease-in-out' } 
          : { height: '400px', display: 'flex', flexDirection: 'column', padding: '20px', transition: 'all 0.3s ease-in-out' }
        }
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
          <h3 style={{ margin: 0 }}>🗺️ Logistics Route</h3>
          <div style={{ display: 'flex', gap: '10px' }}>
            <button 
              onClick={() => setRecenterTrigger(prev => prev + 1)}
              style={btnStyle}
              title="Recenter Map"
            >
              🎯
            </button>
            <button 
              onClick={() => setIsExpanded(!isExpanded)}
              style={btnStyle}
              title={isExpanded ? "Close Map" : "Expand Map"}
            >
              {isExpanded ? '✖' : '⤢'}
            </button>
          </div>
        </div>
        
        <div style={{ flex: 1, borderRadius: '12px', overflow: 'hidden', border: '1px solid var(--border)' }}>
          <MapContainer center={center} zoom={5} style={{ height: '100%', width: '100%' }}>
            {/* Back to standard OpenStreetMap - No API Key Required! */}
            <TileLayer
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
            />
            
            <MapController sellerCoords={sellerCoords} buyerCoords={buyerCoords} isExpanded={isExpanded} recenterTrigger={recenterTrigger} />

            {sellerCoords && (
              <Marker position={sellerCoords} icon={sellerIcon} />
            )}
            
            {buyerCoords && (
              <Marker position={buyerCoords} icon={buyerIcon} />
            )}

            {sellerCoords && buyerCoords && (
              <Polyline 
                positions={[sellerCoords, buyerCoords]} 
                color="#10b981" 
                dashArray="10, 10" 
                weight={3} 
                opacity={0.8} 
              />
            )}
          </MapContainer>
        </div>
        <div style={{ display: 'flex', gap: '15px', marginTop: '15px', fontSize: '13px', color: 'var(--text-muted)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ width: '12px', height: '12px', borderRadius: '50%', backgroundColor: '#ef4444' }}></div> Seller Location
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ width: '12px', height: '12px', borderRadius: '50%', backgroundColor: '#10b981' }}></div> Buyer Location
          </div>
        </div>
      </div>
    </div>
  );
};

export default MatchMap;

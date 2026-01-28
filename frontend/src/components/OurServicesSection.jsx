import React, { useState, useEffect, useCallback } from "react";

const OurServicesSection = () => {
  const [expandedIndex, setExpandedIndex] = useState(null);

  const services = [
    {
      title: "Systems Strategy",
      subtitle: "Digital Transformation Roadmap",
      description:
        "We design comprehensive transformation strategies that align technology with your business goals. Through detailed process mapping, stakeholder interviews, and competitive analysis, we identify automation opportunities and create phased implementation plans. Our roadmaps balance quick wins with long-term vision, ensuring you see value at every stage while building toward sustainable digital maturity.",
      image: "/system-strategy-digital-transformation.jpeg",
    },
    {
      title: "Infrastructure Design",
      subtitle: "Automation Architecture & Integration",
      description:
        "From workflow automation platforms to cloud infrastructure, we architect the technical backbone that makes automation possible. We design systems that connect your existing tools, eliminate data silos, and create seamless information flow across departments. Our infrastructure solutions are built with scalability in mind.",
      image: "/infrastructure-digital-transformation.jpeg",
    },
    {
      title: "Execution Support",
      subtitle: "Implementation Acceleration & Optimization",
      description:
        "Transformation stalled mid-flight? We diagnose what's blocking progress and inject momentum back into your initiatives. Our team steps in to troubleshoot failing automations, reconfigure workflows, retrain teams, and get implementations back on track. Whether you're facing technical challenges or user adoption issues, we provide tactical support.",
      image: "/execution-support-digital-transformation.jpeg",
    },
    {
      title: "AI & Data Integration",
      subtitle: "Intelligent Automation & Machine Learning",
      description:
        "We embed AI into your workflows where it delivers measurable impact—not just for the sake of innovation. From predictive analytics that forecast demand to natural language processing that automates customer service, we implement AI solutions grounded in real business needs.",
      image: "/ai-data-digital-transformation.jpeg",
    },
    {
      title: "Regulatory Guidance",
      subtitle: "Compliance Automation & Risk Management",
      description:
        "We help you automate compliance processes while maintaining full regulatory alignment. Our consultants understand industry-specific requirements and build automation frameworks that document, audit, and report automatically. We implement approval workflows, audit trails, and compliance dashboards.",
      image: "/regulatory-guidence-digital-transformation.jpeg",
    },
    {
      title: "Collaborative Ops",
      subtitle: "Change Management & Team Enablement",
      description:
        "Technology transformation succeeds or fails based on people adoption. We facilitate the human side of digital change through training programs, change management frameworks, and collaborative workshops that bring teams along the journey. We work across departments to align stakeholders and create shared ownership.",
      image: "/collaborative-ops-digital-transformation.jpeg",
    },
  ];

  const handleCardClick = useCallback((index) => {
    setExpandedIndex(expandedIndex === index ? null : index);
  }, [expandedIndex]);

  const handleOverlayClick = useCallback(() => {
    setExpandedIndex(null);
  }, []);

  // Close on Escape key
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.key === "Escape") {
        setExpandedIndex(null);
      }
    };

    if (expandedIndex !== null) {
      document.addEventListener("keydown", handleKeyDown);
      document.body.style.overflow = "hidden";
    }

    return () => {
      document.removeEventListener("keydown", handleKeyDown);
      document.body.style.overflow = "unset";
    };
  }, [expandedIndex]);

  return (
    <section className="bg-black py-20 px-6 transition-colors duration-500 min-h-screen">
      <div className="max-w-6xl mx-auto">
        {/* HEADER */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-16">
          <div>
            <p className="text-xs uppercase tracking-[0.2em] text-gray-500 mb-3">
              Our Services
            </p>
            <h2 className="text-3xl md:text-4xl font-bold text-white leading-tight">
              How We Support You
            </h2>
          </div>

          <div className="flex items-end">
            <p className="text-gray-400 text-sm max-w-sm lg:ml-auto leading-relaxed">
              Everything we do is designed to automate, optimise, and integrate
              your systems – so your business operates smarter and scales
              faster.
            </p>
          </div>
        </div>

        {/* SERVICES GRID - Compact 3-column layout */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {services.map((service, index) => (
            <div
              key={index}
              onClick={() => handleCardClick(index)}
              className={`
                group relative bg-gray-900/50 rounded-xl overflow-hidden cursor-pointer
                transition-all duration-300 ease-out
                hover:bg-gray-900/70 hover:scale-[1.02]
                ${expandedIndex !== null && expandedIndex !== index ? "opacity-30 pointer-events-none" : ""}
              `}
            >
              {/* Image */}
              <div className="relative h-36 overflow-hidden">
                <img
                  src={service.image}
                  alt={service.title}
                  className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-gray-900 via-transparent to-transparent" />
              </div>

              {/* Content */}
              <div className="p-5 relative">
                {/* Click for more indicator */}
                <div className="absolute top-4 right-4 w-7 h-7 rounded-full border border-gray-600
                              flex items-center justify-center transition-all duration-300
                              group-hover:border-[#0045EF] group-hover:bg-[#0045EF]/10">
                  <svg
                    className="w-3.5 h-3.5 text-gray-500 transition-colors duration-300 group-hover:text-[#0045EF]"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
                  </svg>
                </div>

                {/* Title - Big and Bold */}
                <h3 className="text-xl font-bold text-white mb-1 pr-10 leading-tight">
                  {service.title}
                </h3>

                {/* Subtitle - Same size as before */}
                <p className="text-[#0045EF] text-xs font-medium">
                  {service.subtitle}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* CTA SECTION */}
        <div className="mt-16 text-center">
          <h3 className="text-2xl font-bold text-white mb-5">
            Ready to transform your operations?
          </h3>
          <a
            href="/contact"
            className="inline-flex items-center gap-2 px-6 py-3 rounded-full bg-[#0045EF] text-white
                       text-sm font-semibold transform transition-all duration-300
                       hover:scale-105 hover:shadow-lg hover:shadow-[#0045EF]/25"
          >
            Get Started
            <span className="bg-white text-[#0045EF] w-6 h-6 flex items-center justify-center rounded-full text-sm">
              &rarr;
            </span>
          </a>
        </div>
      </div>

      {/* EXPANDED CARD OVERLAY */}
      {expandedIndex !== null && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center p-6"
          onClick={handleOverlayClick}
        >
          {/* Backdrop */}
          <div className="absolute inset-0 bg-black/80 backdrop-blur-sm" />

          {/* Expanded Card */}
          <div
            className="relative bg-gray-900 rounded-2xl overflow-hidden max-w-2xl w-full
                       shadow-2xl shadow-black/50 animate-scale-in"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Close button */}
            <button
              onClick={handleOverlayClick}
              className="absolute top-4 right-4 z-10 w-10 h-10 rounded-full bg-black/50
                        flex items-center justify-center transition-all duration-300
                        hover:bg-black/70 group"
            >
              <svg
                className="w-5 h-5 text-gray-400 group-hover:text-white transition-colors"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
              >
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>

            {/* Image */}
            <div className="relative h-56 overflow-hidden">
              <img
                src={services[expandedIndex].image}
                alt={services[expandedIndex].title}
                className="w-full h-full object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-gray-900 via-gray-900/50 to-transparent" />
            </div>

            {/* Content */}
            <div className="p-8 -mt-12 relative">
              <h3 className="text-3xl font-bold text-white mb-2">
                {services[expandedIndex].title}
              </h3>
              <p className="text-[#0045EF] text-sm font-semibold mb-5">
                {services[expandedIndex].subtitle}
              </p>
              <p className="text-gray-300 text-sm leading-relaxed">
                {services[expandedIndex].description}
              </p>
            </div>
          </div>
        </div>
      )}

      {/* Animation keyframes via style tag */}
      <style>{`
        @keyframes scale-in {
          from {
            opacity: 0;
            transform: scale(0.95);
          }
          to {
            opacity: 1;
            transform: scale(1);
          }
        }
        .animate-scale-in {
          animation: scale-in 0.2s ease-out forwards;
        }
      `}</style>
    </section>
  );
};

export default OurServicesSection;
